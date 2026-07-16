# LinkedIn Profile Optimizer

**LinkedIn audit para desenvolvedores, product managers, business managers e profissionais de dados** — receba mais contatos de recrutadores.

Envie o PDF do seu perfil + scores do [SSI](https://www.linkedin.com/sales/ssi) e receba um diagnóstico de posicionamento com plano de ação e prompt pronto para reescrever headline, About e experiências — **com cargos, exemplos e dicas de SSI sob medida para a sua carreira**.

Sem scraping. Sem risco de ban. Seus dados não ficam salvos permanentemente.

## Trilhas de carreira

Escolha a trilha e todo o diagnóstico se adapta a ela — cargos, palavras-chave, fórmula da headline, exemplos de About/experiências e dicas de SSI:

| Trilha | 3º bloco da headline | Exemplos de cargo |
|--------|----------------------|-------------------|
| **Dev / Engenharia** | Tecnologias (`GCP · Airflow · BigQuery`) | Backend, Frontend, Data, DevOps, Mobile, Staff |
| **Product Manager** | Competências & Ferramentas (`Discovery · A/B Testing · SQL`) | PM, Growth PM, B2B/SaaS PM, Data PM, AI/ML PM, Group PM, APM |
| **Business Manager** | Alavancas & Ferramentas (`Forecasting · Negociação · Salesforce`) | Business Manager, Comercial, Operações, BizDev, Estratégia/BizOps, Growth, General Manager |
| **Dados (Data / Analytics)** | Stack & Ferramentas (`dbt · SQL · BigQuery · Airflow`) | Data Analyst, Analytics Engineer, Data Engineer, BI Analyst, Data Scientist |

A headline segue sempre o mesmo padrão de 3 blocos — `Posição | Áreas fortes | 3º bloco (com ·)` — só o conteúdo do 3º bloco muda por carreira.

## Instalação

```bash
pip install -r requirements.txt
```

## Interface web (recomendado)

```bash
python -m linkedin_optimizer serve
```

Abra **http://127.0.0.1:8000**

## Como gerar o PDF do seu perfil

1. Acesse o **seu perfil** no LinkedIn (web): clique na sua foto → **Ver perfil**.
2. Logo abaixo da foto/headline, clique no botão **More** / **Mais** (ao lado de *Add profile section*).
3. Selecione **Save to PDF** / **Salvar em PDF**.
4. O LinkedIn gera e baixa um PDF (geralmente em `Downloads`) — é esse arquivo que você envia aqui.

> Dica: use o LinkedIn no **navegador (desktop)**. No app do celular a opção pode não aparecer.
> O PDF não traz Featured nem foto — isso é esperado; a auditoria avisa o que verificar manualmente.

### Fluxo na página

1. **Escolha a trilha** — Dev, Product Manager, Business Manager ou Dados (Data / Analytics)
2. **Escolha o cargo-alvo** — a lista se adapta à trilha (Analytics Engineer, Growth PM, Gerente Comercial, etc.)
3. **Mercado** — Brasil ou Gringa
4. **Upload do PDF** — LinkedIn → Perfil → Mais → *Salvar em PDF*
5. **SSI** — abra [linkedin.com/sales/ssi](https://www.linkedin.com/sales/ssi) e digite os 4 scores com decimais (ex: 17.42, 10.01, 11, 15.6)
6. **Analisar** → score, pilares fracos, correções críticas, **prompt por erro** + relatório + prompt LLM completo

## CLI (alternativa)

```bash
# PDF → YAML draft
python -m linkedin_optimizer ingest --pdf perfil.pdf --out profile.yaml

# Auditar YAML
python -m linkedin_optimizer audit --profile profile.yaml --out report.md --prompt llm_prompt.md
```

## O que é analisado

As regras são as mesmas; o vocabulário e os exemplos mudam por trilha.

| Área | O que a auditoria checa |
|------|-------------------------|
| Headline | padrão `Posição \| Áreas fortes \| 3º bloco (com ·)`; palavras-chave do cargo; sem buzzwords |
| Idioma | Gringa → exige perfil em inglês (English em Languages) |
| About | narrativa com escala, empresas, domínios e provas; métricas concretas; ~1000–2000 chars |
| Experiências | máx 5 bullets · ~3 linhas · ação + métrica + contexto/ferramenta + impacto |
| Skills | PDF exporta só top 3 — fixe as mais relevantes no LinkedIn |
| SSI | qual pilar está travando inbound (brand, network, engage, relationships), com dicas por carreira |

O **3º bloco da headline** é o que mais muda: `Tecnologias` (dev), `Competências & Ferramentas` (product), `Alavancas & Ferramentas` (business).

## Escala SSI (total 0–100)

| Faixa | Classificação |
|-------|---------------|
| &lt; 30 | Fraco |
| 30–49 | Mediano |
| 50+ | Bom |

## Estrutura

```
linkedin-profile-optimizer/
├── linkedin_optimizer/
│   ├── web/             # interface web (seletor de trilha + upload)
│   │   ├── app.py
│   │   ├── templates/
│   │   └── static/
│   ├── tracks.py        # registry das trilhas + trilha dev
│   ├── track_content.py # conteúdo vetado de product, business & data
│   ├── dev_presets.py   # cargos de dev + keywords
│   ├── service.py
│   ├── ingest/
│   ├── audit/           # regras track-aware (headline, about, exp, ssi, prompts)
│   └── report/
├── templates/
│   ├── profile.example.yaml
│   ├── profile.product-example.yaml
│   ├── profile.business-example.yaml
│   └── profile.data-example.yaml
└── tests/               # pytest (python -m pytest)
```

Para adicionar uma trilha nova ou ajustar cargos/keywords/dicas, edite `tracks.py` / `track_content.py`.

## Testes

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Privacidade

PDFs são processados e apagados após o parse.

## Limitações

- Parse de PDF é best-effort — layouts do LinkedIn variam.
- Scores do SSI são digitados manualmente (copie do LinkedIn).
- Reescrita criativa (headlines, About) via prompt LLM, não por regras.
- Métricas nos exemplos são ilustrativas — troque pelos seus números reais antes de publicar.
