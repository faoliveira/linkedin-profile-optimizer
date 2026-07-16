"""Career-track registry.

The audit heuristics are the same for everyone, but the *vocabulary* changes by
career. A career track parametrizes:

- role presets (keywords + the 3 headline blocks);
- the headline formula labels + a canonical example;
- the About / experience-bullet examples and the bullet formula wording;
- the SSI improvement tips (search strings, DM templates, post ideas);
- the persona used in the AI "fix" prompts.

Each track dict has the shape documented in ``_TRACK_KEYS``. Downstream modules
never hardcode "dev" — they read the active track from ``Target.track`` and look
it up here via :func:`get_track`.
"""

from __future__ import annotations

from .dev_presets import DEV_ROLES

DEFAULT_TRACK = "dev"

# Keys every track dict must provide (kept here as living documentation).
_TRACK_KEYS = (
    "key", "label", "badge", "hero_sub",
    "roles", "default_role",
    "headline",           # {block2_label, block3_label, block3_concept, block3_hint, example}
    "about_example", "about_guide", "about_metric_hint",
    "bullet_example", "bullet_format", "action_verb_examples",
    "buzzword_fix",
    "persona", "coach_persona", "default_tone",
    "seniority_options", "seniority_prefixes",
    "ssi_tips",
)

SSI_PILLARS = ("professional_brand", "find_people", "engage_insights", "build_relationships")


# --------------------------------------------------------------------------- #
# DEV
# --------------------------------------------------------------------------- #

_DEV_ABOUT_EXAMPLE = (
    "I'm a Senior Data Engineer and Cloud Data Architect with 6+ years of experience "
    "focused on helping create and support scalable, reliable, and governed data platforms "
    "across GCP and Azure. At ShopNova, I work on petabyte-scale data platforms supporting "
    "2,000+ pipelines, 500+ Airflow/Composer DAGs, and large-scale GCP workloads. "
    "My work spans cloud data architecture, orchestration, observability, infrastructure "
    "automation, CDP pipelines, and AI-driven remediation. Before ShopNova, I worked as a "
    "Senior Data Engineer at DataForge, delivering cloud data platforms for Fortune 500 "
    "clients in retail and manufacturing — including migrating 132 legacy pipelines and reducing a profit-sharing "
    "process from 2 days to 10 minutes. My strongest areas are Cloud Data Architecture, "
    "Data Engineering, Airflow/Composer, GCP, Azure, BigQuery, Dataproc, Databricks, "
    "PySpark, Terraform, Kubernetes, CDP, Observability, and AI Automation."
)

_DEV_BULLET_EXAMPLE = (
    "Productionized a multi-agent AI remediation platform using Google ADK, "
    "FastAPI, LLMs, RAG, Kubernetes, and GitHub-hosted runbooks, resolving "
    "~70% of recurring low-risk KTLO incidents across Airflow, Dataproc, BigQuery, "
    "and Keboola"
)

_DEV_SSI_TIPS = {
    "professional_brand": {
        "weak": [
            "Seu perfil está mal posicionado — recrutadores não entendem em 5 segundos o que você faz.",
            "Reescreva a headline no padrão: Posição | Áreas fortes | Tecnologias (ex: Senior Data Engineer | Data Platform, CDP & Reliability | GCP · Airflow · BigQuery · Spark · Terraform · AI Automation).",
            "Reescreva o About em inglês se busca vaga internacional: quem você é, escala, métricas, stack e CTA.",
            "Adicione foto profissional e banner com sua stack ou área (GCP, Data, AI).",
            "Preencha a Featured section: artigo técnico, projeto GitHub, certificação ou post de autoridade.",
            "Fixe as 3 skills mais relevantes ao cargo que você busca.",
            "Peça 2–3 recomendações de gestores ou colegas com cargo similar ao que você quer.",
        ],
        "ok": [
            "Bom começo — refine headline e About com mais uma métrica concreta.",
            "Adicione Featured section se ainda estiver vazia.",
        ],
        "strong": [
            "Marca profissional forte. Mantenha headline e About atualizados a cada mudança de foco.",
        ],
    },
    "find_people": {
        "weak": [
            "Sua rede está fraca para inbound — adicione recrutadores e pessoas da mesma área.",
            "No search do LinkedIn, busque: \"Technical Recruiter\" + sua stack (ex: Data Engineer recruiter GCP).",
            "Busque o cargo-alvo (ex: \"Senior Data Engineer\") e conecte com 10–20 pessoas por semana.",
            "Busque \"Talent Acquisition\" + empresa-alvo (onde você quer trabalhar) e adicione os recrutadores.",
            "Conecte com colegas de empresas onde você quer trabalhar — mesmo sem conversar ainda.",
            "Siga páginas de empresas-alvo e comente nos posts delas (ajuda o algoritmo a te mostrar).",
            "Use o filtro People → Current company → cargo para mapear quem já está na posição que você quer.",
        ],
        "ok": [
            "Rede razoável — dobre conexões com recrutadores da sua stack esta semana.",
            "Busque \"Hiring Data Engineer\" ou \"We're hiring\" nos posts e conecte com quem publicou.",
        ],
        "strong": [
            "Rede bem direcionada. Continue adicionando recrutadores de empresas-alvo.",
        ],
    },
    "engage_insights": {
        "weak": [
            "Você quase não engaja — o algoritmo não mostra seu perfil para recrutadores.",
            "Sei que é chato, mas ajuda muito: curta e comente posts de líderes da sua área (3–5x por semana).",
            "Faça pelo menos 1 post técnico por semana. O ideal é 1 por dia (mesmo curto).",
            "Ideias de post: problema que você resolveu, stack que usa, lição de projeto, opinião sobre trend.",
            "Comente com valor (não só \"ótimo post\") — recrutadores veem comentários públicos.",
            "Compartilhe artigo técnico com 2 linhas do porquê importa para você.",
            "Republique posts de Data Engineering / sua stack com sua perspectiva.",
        ],
        "ok": [
            "Engajamento mediano — suba para 1 post técnico/semana + comentários diários.",
            "Agende 15 min/dia só para comentar em 3 posts do nicho.",
        ],
        "strong": [
            "Bom engajamento. Mantenha consistência — o algoritmo recompensa frequência.",
        ],
    },
    "build_relationships": {
        "weak": [
            "Você adiciona pessoas mas não conversa — conexão parada não vira contato.",
            "Adicione pessoas que você já conhece (ex-colegas, faculdade, meetups) e mande mensagem.",
            "Template: \"Oi [nome], vi que você trabalha com [X]. Também atuo com [stack]. Vamos nos conectar!\"",
            "Responda DMs de recrutadores em menos de 24h — mesmo para dizer que não tem interesse agora.",
            "Após conectar com recrutador, envie nota curta: stack + disponibilidade + tipo de vaga.",
            "Reative conexões antigas: \"Oi, faz tempo! Estou aberto a oportunidades em [área].\"",
            "Participe de grupos do LinkedIn da sua stack e interaja nos posts.",
        ],
        "ok": [
            "Relacionamentos ok — foque em follow-up com recrutadores que já te adicionaram.",
            "Marque 30 min/semana para responder DMs e mensagens pendentes.",
        ],
        "strong": [
            "Boa construção de relacionamentos. Continue nutriendo conexões com recrutadores ativos.",
        ],
    },
}

DEV_TRACK = {
    "key": "dev",
    "label": "Desenvolvimento / Engenharia",
    "badge": "Para desenvolvedores",
    "hero_sub": "Audite seu perfil em minutos: envie o PDF do LinkedIn + scores do SSI e descubra o que está impedindo recrutadores de te chamarem.",
    "roles": DEV_ROLES,
    "default_role": "data-engineer",
    "headline": {
        "block2_label": "Áreas de trabalho mais fortes",
        "block3_label": "Tecnologias",
        "block3_concept": "tecnologias",
        "block3_hint": "tecnologias que você usa ou quer ser contactado por, separadas com · (ex: GCP · Airflow · BigQuery)",
        "example": (
            "Senior Data Engineer | Data Platform, CDP & Reliability | "
            "GCP · Airflow · BigQuery · Spark · Terraform · AI Automation"
        ),
    },
    "about_example": _DEV_ABOUT_EXAMPLE,
    "about_guide": (
        "Modelo: abertura com anos + foco → empresa atual com escala/métricas → "
        "áreas de atuação → experiência anterior com provas → lista de domínios/stack."
    ),
    "about_metric_hint": "pipelines, escala, % de melhoria, anos de experiência, clientes.",
    "bullet_example": _DEV_BULLET_EXAMPLE,
    "bullet_format": (
        "O que foi feito + métricas em destaque + tecnologias usadas + "
        "impacto para a empresa (~3 linhas máx por bullet, máx 5 bullets por experiência)"
    ),
    "action_verb_examples": "Led, Built, Productionized, Migrated, Implemented…",
    "buzzword_fix": "Troque por stack, domínio e áreas concretas.",
    "persona": "desenvolvedores",
    "coach_persona": "desenvolvedores que querem mais inbound de recrutadores",
    "default_tone": "technical",
    "seniority_options": [
        ("junior", "Junior"),
        ("mid", "Mid-level"),
        ("senior", "Senior"),
        ("staff", "Staff / Principal"),
        ("lead", "Tech Lead"),
    ],
    "seniority_prefixes": {
        "junior": "Junior",
        "mid": "",
        "senior": "Senior",
        "staff": "Staff",
        "lead": "Tech Lead",
        "manager": "",
        "executive": "",
    },
    "ssi_tips": _DEV_SSI_TIPS,
}


# --------------------------------------------------------------------------- #
# PRODUCT and BUSINESS are populated from vetted content in track_content.py.
# --------------------------------------------------------------------------- #

from .track_content import BUSINESS_TRACK, DATA_TRACK, PRODUCT_TRACK  # noqa: E402

TRACKS: dict[str, dict] = {
    "dev": DEV_TRACK,
    "product": PRODUCT_TRACK,
    "business": BUSINESS_TRACK,
    "data": DATA_TRACK,
}

# Display order for the UI (dev kept first for backward compatibility).
TRACK_ORDER = ["dev", "product", "business", "data"]


def get_track(track_key: str | None) -> dict:
    """Return the track config for ``track_key`` (falls back to the default)."""
    return TRACKS.get(track_key or DEFAULT_TRACK, TRACKS[DEFAULT_TRACK])


def get_roles(track_key: str | None) -> dict:
    return get_track(track_key)["roles"]


def get_role(track_key: str | None, role_key: str) -> dict:
    return get_roles(track_key).get(role_key, {})


def default_role_key(track_key: str | None) -> str:
    return get_track(track_key)["default_role"]


def headline_example(track_key: str | None) -> str:
    return get_track(track_key)["headline"]["example"]


def ssi_tips(track_key: str | None, pillar: str, rating: str) -> list[str]:
    """Rating is one of ``weak`` | ``ok`` | ``strong``."""
    tips = get_track(track_key)["ssi_tips"].get(pillar, {})
    return list(tips.get(rating, []))
