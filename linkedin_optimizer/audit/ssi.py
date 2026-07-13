from __future__ import annotations

from ..models import SSI
from ..tracks import ssi_tips as _track_ssi_tips

# Pillar identity (universal). The actionable tips per pillar live in tracks.py,
# because they change with the career (search strings, post ideas, DM templates).
PILLAR_META: dict[str, dict] = {
    "professional_brand": {
        "label": "Establish your professional brand",
        "color": "orange",
        "color_pt": "Laranja",
        "meaning": "Quão bem seu perfil vende quem você é para recrutadores.",
    },
    "find_people": {
        "label": "Find the right people",
        "color": "purple",
        "color_pt": "Roxo",
        "meaning": "Se sua rede não tem recrutadores e profissionais da sua área, você não aparece para quem contrata.",
    },
    "engage_insights": {
        "label": "Engage with insights",
        "color": "green",
        "color_pt": "Verde",
        "meaning": "LinkedIn premia quem interage. Sem curtir, comentar e postar, você fica invisível.",
    },
    "build_relationships": {
        "label": "Build relationships",
        "color": "teal",
        "color_pt": "Verde-água",
        "meaning": "Conexão sem conversa não gera oportunidade. Relacionamento sim.",
    },
}

# Map internal rating -> tip bucket key used in tracks.ssi_tips.
_RATING_TO_BUCKET = {"fraco": "weak", "ok": "ok", "forte": "strong"}


def _rating(score: float) -> str:
    if score >= 18:
        return "forte"
    if score >= 12:
        return "ok"
    return "fraco"


def _total_rating(total: float) -> dict:
    """LinkedIn SSI total scale (0-100): <30 fraco, 30-49 mediano, 50+ bom."""
    if total >= 50:
        return {
            "rating": "bom",
            "color": "green",
            "summary": "SSI bom (50+). Você já tem presença — agora foque em consistência e no pilar mais fraco.",
        }
    if total >= 30:
        return {
            "rating": "mediano",
            "color": "orange",
            "summary": "SSI mediano (30-49). Está no caminho, mas ainda perde inbound. Suba o pilar mais fraco para passar de 50.",
        }
    return {
        "rating": "fraco",
        "color": "red",
        "summary": "SSI fraco (abaixo de 30). Recrutadores quase não te encontram. Priorize rede e engajamento já.",
    }


def _tips_for_pillar(track_key: str | None, key: str, rating: str) -> list[str]:
    return _track_ssi_tips(track_key, key, _RATING_TO_BUCKET.get(rating, "weak"))


def interpret_ssi(ssi: SSI, track_key: str | None = None) -> dict:
    result: dict = {
        "total": ssi.total,
        "total_rating": None,
        "pillars": [],
        "weakest": None,
        "action_plan": [],
    }
    if ssi.total is not None:
        result["total_rating"] = _total_rating(ssi.total)
    pillars = {
        "professional_brand": ssi.professional_brand,
        "find_people": ssi.find_people,
        "engage_insights": ssi.engage_insights,
        "build_relationships": ssi.build_relationships,
    }
    scored = []
    for key, value in pillars.items():
        if value is None:
            continue
        meta = PILLAR_META[key]
        rating = _rating(value)
        tips = _tips_for_pillar(track_key, key, rating)
        entry = {
            "key": key,
            "label": meta["label"],
            "color": meta["color"],
            "color_pt": meta["color_pt"],
            "meaning": meta["meaning"],
            "score": value,
            "rating": rating,
            "advice": tips[0] if tips else "",
            "tips": tips,
        }
        result["pillars"].append(entry)
        scored.append((value, entry))

    if scored:
        scored.sort(key=lambda x: x[0])
        result["weakest"] = scored[0][1]
        for _, pillar in scored[:2]:
            if pillar["rating"] == "fraco":
                result["action_plan"].extend(pillar["tips"][:3])

    return result
