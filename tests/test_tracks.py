"""Tests for the multi-career-track audit (dev / product / business / data)."""

from __future__ import annotations

import pytest

from linkedin_optimizer.audit.content import about_example, bullet_example, bullet_format
from linkedin_optimizer.audit.headline import (
    headline_example,
    headline_format,
    suggest_headline,
    validate_headline_structure,
)
from linkedin_optimizer.audit.rules import audit_profile
from linkedin_optimizer.audit.ssi import interpret_ssi
from linkedin_optimizer.models import SSI, Experience, Profile
from linkedin_optimizer.report.render import render_llm_prompt, render_report
from linkedin_optimizer.service import build_target
from linkedin_optimizer.tracks import TRACK_ORDER, TRACKS, get_track

ALL_TRACKS = ["dev", "product", "business", "data"]

REQUIRED_KEYS = {
    "key", "label", "badge", "hero_sub", "roles", "default_role", "headline",
    "about_example", "about_guide", "about_metric_hint", "bullet_example",
    "bullet_format", "action_verb_examples", "buzzword_fix", "persona",
    "coach_persona", "default_tone", "seniority_options", "seniority_prefixes",
    "ssi_tips",
}
SSI_PILLARS = ["professional_brand", "find_people", "engage_insights", "build_relationships"]

# Tokens that are dev-only; they must not leak into product/business headlines.
DEV_LEAK_TOKENS = ["dbt", "Airflow", "BigQuery", "Kubernetes", "Terraform", "GCP", "PySpark"]


def _profile_for(track_key: str) -> Profile:
    cfg = get_track(track_key)
    role_key = cfg["default_role"]
    target = build_target(role_key, "gringa", "senior", "en", track=track_key)
    return Profile(
        name="Fulano de Tal",
        headline="",
        about="",
        experiences=[Experience(title=cfg["roles"][role_key]["role"], company="Acme", bullets=[])],
        languages=[],
        ssi=SSI(9.0, 7.0, 5.0, 11.0),
        target=target,
    )


def test_all_tracks_registered():
    assert set(TRACKS) == set(ALL_TRACKS)
    assert TRACK_ORDER[0] == "dev"  # dev stays first (backward compat)


@pytest.mark.parametrize("track_key", ALL_TRACKS)
def test_track_config_complete(track_key):
    cfg = get_track(track_key)
    assert REQUIRED_KEYS <= set(cfg), f"missing keys: {REQUIRED_KEYS - set(cfg)}"
    assert cfg["roles"], "roles must not be empty"
    assert cfg["default_role"] in cfg["roles"]
    hl = cfg["headline"]
    assert {"block2_label", "block3_label", "block3_concept", "block3_hint", "example"} <= set(hl)
    # block3_hint must not carry the "3º bloco:" prefix (it is inserted by the validator).
    assert not hl["block3_hint"].lstrip().lower().startswith("3º bloco")


@pytest.mark.parametrize("track_key", ALL_TRACKS)
def test_headline_example_and_roles_use_middot(track_key):
    cfg = get_track(track_key)
    ex = headline_example(track_key)
    assert ex.count("|") == 2, "headline must have 3 blocks"
    assert "·" in ex.split("|")[2], "block 3 must use the middle dot"
    for rk, rv in cfg["roles"].items():
        assert "·" in rv["headline_tech"], f"{track_key}:{rk} block-3 must use ·"
        assert rv["keywords"], f"{track_key}:{rk} needs keywords"


@pytest.mark.parametrize("track_key", ["product", "business"])
def test_no_dev_stack_leakage(track_key):
    cfg = get_track(track_key)
    blob = " ".join(rv["headline_tech"] for rv in cfg["roles"].values())
    for token in DEV_LEAK_TOKENS:
        assert token not in blob, f"dev token {token!r} leaked into {track_key} headlines"


def test_data_track_uses_data_stack():
    # The data track legitimately owns tooling that is "leakage" for product/business
    # (dbt, Airflow, BigQuery, …) — so it is intentionally excluded from
    # test_no_dev_stack_leakage. Assert those tokens actually show up here.
    assert "data" in TRACK_ORDER
    cfg = get_track("data")
    blob = " ".join(rv["headline_tech"] for rv in cfg["roles"].values())
    assert any(tok in blob for tok in ("dbt", "Airflow", "BigQuery", "Spark"))
    assert cfg["default_role"] in cfg["roles"]


def test_dev_backward_compat_unchanged():
    # Dev canonical example and top SSI tip must stay byte-identical to the original.
    assert headline_example("dev") == (
        "Senior Data Engineer | Data Platform, CDP & Reliability | "
        "GCP · Airflow · BigQuery · Spark · Terraform · AI Automation"
    )
    tips = get_track("dev")["ssi_tips"]["professional_brand"]["weak"]
    assert tips[0].startswith("Seu perfil está mal posicionado")
    assert "Tecnologias" in headline_format("dev")


@pytest.mark.parametrize("track_key", ALL_TRACKS)
def test_build_target_sets_track_and_keywords(track_key):
    cfg = get_track(track_key)
    role_key = cfg["default_role"]
    t = build_target(role_key, "gringa", "senior", "en", track=track_key)
    assert t.track == track_key
    assert t.tone == cfg["default_tone"]
    assert t.keywords == cfg["roles"][role_key]["keywords"]


def test_build_target_defaults_to_dev():
    t = build_target("data-engineer", "gringa", "senior", "en")
    assert t.track == "dev"


@pytest.mark.parametrize("track_key", ALL_TRACKS)
def test_audit_pipeline_runs(track_key):
    prof = _profile_for(track_key)
    findings = audit_profile(prof)
    assert findings, "audit should always produce findings"
    report = render_report(prof, findings)
    prompt = render_llm_prompt(prof, findings)
    assert get_track(track_key)["label"] in prompt
    assert "SSI" in report
    # Every non-ok finding carries a fix prompt.
    for f in findings:
        if f.severity in {"critical", "warning", "info"}:
            assert f.fix_prompt


@pytest.mark.parametrize("track_key", ALL_TRACKS)
def test_ssi_interpret_has_tips(track_key):
    prof = _profile_for(track_key)
    ssi = interpret_ssi(prof.ssi, track_key)
    assert ssi["pillars"]
    for pillar in ssi["pillars"]:
        assert pillar["tips"], f"{track_key}:{pillar['key']} has no tips"


def test_ssi_tips_differ_across_tracks():
    first = {tk: get_track(tk)["ssi_tips"]["find_people"]["weak"][0] for tk in ALL_TRACKS}
    assert len(set(first.values())) == len(ALL_TRACKS), "each track must have distinct SSI guidance"


def test_llm_prompt_block3_label_per_track():
    labels = {}
    for tk in ALL_TRACKS:
        prof = _profile_for(tk)
        prompt = render_llm_prompt(prof, audit_profile(prof))
        labels[tk] = get_track(tk)["headline"]["block3_label"]
        assert labels[tk] in prompt
    assert labels["dev"] == "Tecnologias"
    assert labels["product"] != "Tecnologias"


@pytest.mark.parametrize("track_key", ALL_TRACKS)
def test_validate_headline_structure(track_key):
    ok, msg = validate_headline_structure("Cargo Sênior | Áreas fortes | A · B · C", track_key)
    assert ok, msg
    bad, msg2 = validate_headline_structure("só um bloco", track_key)
    assert not bad and msg2


@pytest.mark.parametrize("track_key", ALL_TRACKS)
def test_content_accessors_track_aware(track_key):
    assert about_example(track_key)
    assert bullet_example(track_key)
    assert bullet_format(track_key)
    # illustrative-metric disclaimers must not sit inside the pasteable example text.
    assert "ilustrativ" not in about_example(track_key).lower()
    assert "ilustrativ" not in bullet_example(track_key).lower()


def test_suggest_headline_shape():
    for tk in ALL_TRACKS:
        cfg = get_track(tk)
        t = build_target(cfg["default_role"], "gringa", "senior", "en", track=tk)
        hl = suggest_headline(t)
        assert hl.count("|") == 2
