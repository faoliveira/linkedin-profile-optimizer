from __future__ import annotations

from ..models import Target
from ..tracks import get_track, headline_example

# Headline formula label (blocks separated by |). The 2nd/3rd block labels change
# per track (dev = "Tecnologias", product/business = competences/tools), so build
# it from the active track.
def headline_format(track_key: str | None = None) -> str:
    hl = get_track(track_key)["headline"]
    return f"{{Posição}} | {{{hl['block2_label']}}} | {{{hl['block3_label']} com ·}}"


# Backward-compatible module constants (default = dev track).
HEADLINE_EXAMPLE = headline_example("dev")
HEADLINE_FORMAT = headline_format("dev")

SENIORITY_LABELS = {
    "junior": "Junior",
    "mid": "",
    "senior": "Senior",
    "staff": "Staff",
    "lead": "Tech Lead",
    "manager": "",
    "executive": "",
}


def seniority_prefix(track_key: str | None, seniority: str) -> str:
    prefixes = get_track(track_key).get("seniority_prefixes", SENIORITY_LABELS)
    return prefixes.get(seniority or "", "")


def headline_segments(text: str) -> list[str]:
    return [part.strip() for part in (text or "").split("|")]


def find_preset(target: Target) -> dict:
    roles = get_track(target.track)["roles"]
    role_lower = (target.role or "").lower()
    for preset in roles.values():
        preset_role = preset.get("role", "").lower()
        if preset_role and (preset_role in role_lower or role_lower in preset_role):
            return preset
    for key, preset in roles.items():
        if key.replace("-", " ") in role_lower:
            return preset
    return {}


def suggest_headline(target: Target, preset: dict | None = None) -> str:
    preset = preset or find_preset(target)
    track = get_track(target.track)
    seniority = seniority_prefix(target.track, target.seniority)
    role = target.role or preset.get("role") or "Profissional"
    position = f"{seniority} {role}".strip() if seniority else role
    areas = preset.get("headline_areas", "Áreas fortes & especialidade")
    techs = preset.get("headline_tech")
    if not techs and target.keywords:
        techs = " · ".join(word.upper() if len(word) <= 4 else word.title() for word in target.keywords[:6])
    if not techs:
        techs = f"{track['headline']['block3_label']} · Ferramentas · Métodos"
    return f"{position} | {areas} | {techs}"


def validate_headline_structure(text: str, track_key: str | None = None) -> tuple[bool, str]:
    track = get_track(track_key)
    hl = track["headline"]
    parts = headline_segments(text)
    if len(parts) != 3:
        return False, (
            f"Use 3 blocos separados por |: {headline_format(track_key)}. "
            f"Ex: {hl['example']}"
        )
    if any(not part for part in parts):
        return False, "Cada bloco entre | precisa ter conteúdo."
    if len(parts[0]) < 5:
        return False, "1º bloco: cargo/posição (ex: Senior Data Engineer)."
    if len(parts[1]) < 5:
        return False, f"2º bloco: {hl['block2_label'].lower()} (ex: {hl['example'].split('|')[1].strip()})."
    if len(parts[2]) < 5:
        return False, f"3º bloco: {hl['block3_hint']}."
    return True, ""
