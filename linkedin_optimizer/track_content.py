"""Vetted LinkedIn positioning content for the Product and Business tracks.

Companion data for :mod:`linkedin_optimizer.tracks`. Same shape as ``DEV_TRACK``.
Metrics inside the example copy are illustrative — the AI fix-prompts instruct
the model never to invent numbers, and the SSI tips remind users to swap in
their real results before publishing. Edit freely to fit your niche.
"""

PRODUCT_TRACK = {
    "key": "product",
    "label": "Produto (Product Manager)",
    "badge": "Para Product Managers",
    "hero_sub": "Posicione seu perfil de Product Manager para atrair recrutadores e hiring managers de produto — headline, Sobre e experiências com métricas de produto que provam impacto real no negócio.",
    "roles": {
        "product-manager": {
            "label": "Product Manager (Generalista)",
            "role": "Product Manager",
            "keywords": [
                "product discovery",
                "roadmap",
                "a/b testing",
                "analytics",
                "stakeholder management",
                "north star",
                "sql"
            ],
            "headline_areas": "Discovery, Roadmap & Métricas de Produto",
            "headline_tech": "Discovery Contínuo · A/B Testing · Roadmapping · Analytics · North-Star · SQL"
        },
        "growth-pm": {
            "label": "Growth PM",
            "role": "Growth Product Manager",
            "keywords": [
                "growth",
                "activation",
                "retention",
                "funnel",
                "experimentation",
                "a/b testing",
                "onboarding",
                "sql",
                "product-led growth (plg)"
            ],
            "headline_areas": "Growth, Ativação & Retenção",
            "headline_tech": "Experimentação · A/B Testing · Growth Loops · Funnels · Amplitude · SQL"
        },
        "b2b-saas-pm": {
            "label": "B2B / SaaS PM",
            "role": "B2B Product Manager",
            "keywords": [
                "b2b",
                "saas",
                "enterprise",
                "product discovery",
                "roadmap",
                "arr",
                "jtbd",
                "net revenue retention (nrr)",
                "plg"
            ],
            "headline_areas": "Produto B2B, Enterprise & Expansão de Receita",
            "headline_tech": "Discovery · JTBD · Roadmapping · ARR/Churn · Salesforce · Pendo · Jira"
        },
        "data-analytics-pm": {
            "label": "Data / Analytics PM",
            "role": "Data Product Manager",
            "keywords": [
                "data product",
                "analytics",
                "sql",
                "experimentation",
                "metrics",
                "dashboards",
                "ml products",
                "north star"
            ],
            "headline_areas": "Data Products, Métricas & Experimentação",
            "headline_tech": "SQL · Amplitude · Looker · A/B Testing · Métricas / North-Star · Data Storytelling"
        },
        "ai-ml-pm": {
            "label": "AI / ML PM",
            "role": "AI Product Manager",
            "keywords": [
                "ai product",
                "llm",
                "ml products",
                "evaluation",
                "product discovery",
                "analytics",
                "roadmap",
                "experimentation"
            ],
            "headline_areas": "Produtos de IA, LLMs & Machine Learning",
            "headline_tech": "AI/LLM · Discovery · Evals · A/B Testing · Analytics · SQL · Roadmapping"
        },
        "platform-technical-pm": {
            "label": "Platform / Technical PM",
            "role": "Technical Product Manager",
            "keywords": [
                "platform",
                "api",
                "technical product",
                "developer experience",
                "system design",
                "roadmap",
                "sql"
            ],
            "headline_areas": "Plataforma, APIs & Developer Experience",
            "headline_tech": "APIs · System Design · Developer Experience · Roadmapping · SQL · Postman"
        },
        "group-lead-pm": {
            "label": "Group / Lead PM",
            "role": "Group Product Manager",
            "keywords": [
                "product leadership",
                "product strategy",
                "okrs",
                "mentoring",
                "roadmap",
                "north star",
                "stakeholder management"
            ],
            "headline_areas": "Estratégia de Produto, Liderança & OKRs",
            "headline_tech": "Product Strategy · OKRs · Discovery · Mentoria · Roadmapping · Métricas"
        },
        "associate-pm": {
            "label": "APM / Associate PM",
            "role": "Associate Product Manager",
            "keywords": [
                "associate product manager",
                "product discovery",
                "user research",
                "analytics",
                "a/b testing",
                "roadmap"
            ],
            "headline_areas": "Discovery, Pesquisa & Execução de Produto",
            "headline_tech": "User Research · Discovery · A/B Testing · Analytics · SQL · Roadmapping"
        }
    },
    "default_role": "product-manager",
    "headline": {
        "block2_label": "Áreas fortes de produto",
        "block3_label": "Competências & Ferramentas",
        "block3_concept": "competências, métodos e ferramentas de produto",
        "block3_hint": "competências, métodos e ferramentas de produto que você domina ou quer ser contactado por, separadas com · (ex: Discovery · Experimentação · A/B Testing · Analytics · SQL · Amplitude · Jira). NÃO é stack de software — é o repertório de produto que faz o recrutador te chamar",
        "example": "Senior Product Manager | Growth, Retenção & Discovery | Experimentação · A/B Testing · Analytics · SQL · Amplitude · Roadmapping"
    },
    "about_example": "Sou Product Manager Sênior com 7+ anos de experiência liderando produtos digitais data-driven em SaaS B2B e marketplaces, com foco em discovery contínuo, growth e retenção. Na Nuvora (fintech, 3M+ usuários ativos), lidero a tribo de Onboarding & Ativação: elevei a ativação de novos usuários de 38% para 61% em 3 trimestres e reduzi o churn early-life em 22%, rodando ~15 experimentos por trimestre com ciclos de discovery semanais junto a Eng, Design e Growth. Minha atuação passa por descoberta de produto, priorização (RICE / North Star), definição de métricas, experimentação A/B, roadmap e alinhamento com stakeholders. Antes da Nuvora, fui PM na ShopLoop (marketplace, GMV de R$500M/ano), onde lancei o programa de recompras que gerou +18% de receita recorrente e liderei a migração do checkout, subindo a conversão de 2,1% para 3,4%. Trabalho próximo de dados: modelo métricas em SQL, instrumento eventos e defino a north-star metric com o time de Analytics. Minhas áreas mais fortes são Product Discovery, Growth, Retenção, Experimentação & A/B Testing, Analytics de Produto, Roadmapping, Priorização, Métricas de Produto e gestão de stakeholders.",
    "about_guide": "Modelo: abertura (anos + foco) → empresa atual com escala/métricas de produto → áreas de atuação → empresa anterior com prova (métrica movida) → lista de competências fortes.",
    "about_metric_hint": "ativação, retenção, conversão, NPS, receita/ARR, número de usuários e experimentos rodados.",
    "bullet_example": "Liderei a redesenhada jornada de onboarding com discovery contínuo e 12 experimentos A/B, elevando a ativação de novos usuários de 38% para 61% em 3 trimestres e reduzindo o churn early-life em 22% — +R$4M em receita recorrente anual.",
    "bullet_format": "o que você fez + métrica de produto em destaque (ativação, retenção, conversão, NPS, receita/ARR, churn) + método ou ferramenta usada (discovery, experimento A/B, RICE, Amplitude, SQL) + impacto no negócio — máx. ~3 linhas por bullet e até 5 bullets por cargo.",
    "action_verb_examples": "Descobri, Priorizei, Lancei, Escalei, Aumentei (ativação/retenção/conversão)…",
    "buzzword_fix": "Troque por competências de produto, métricas e domínios concretos.",
    "persona": "Product Managers",
    "coach_persona": "coach de LinkedIn para Product Managers que querem mais inbound de recrutadores e hiring managers de produto",
    "default_tone": "product",
    "seniority_options": [
        [
            "junior",
            "APM (Associate PM)"
        ],
        [
            "mid",
            "Product Manager"
        ],
        [
            "senior",
            "Senior Product Manager"
        ],
        [
            "lead",
            "Group / Lead PM"
        ],
        [
            "executive",
            "Head / Director / VP of Product"
        ]
    ],
    "seniority_prefixes": {
        "junior": "Junior",
        "mid": "",
        "senior": "Senior",
        "staff": "",
        "lead": "Lead",
        "manager": "",
        "executive": ""
    },
    "ssi_tips": {
        "professional_brand": {
            "weak": [
                "Reescreva a headline no padrão de 3 blocos: Cargo | Áreas fortes | Competências/Métodos — ex: 'Senior Product Manager | B2B SaaS · Growth · Marketplaces | Discovery · A/B Testing · Roadmapping · Analytics · SQL'.",
                "No 3º bloco NÃO liste stack de dev: liste competências de produto — Discovery, Experimentação, A/B Testing, Roadmapping, Analytics, SQL, Jira, Amplitude, Mixpanel.",
                "Coloque foto profissional e um banner com sua proposta de valor (ex: 'PM focado em ativação e retenção em SaaS B2B').",
                "Reescreva o About no modelo: abertura (anos + foco) → empresa atual com escala/métricas → áreas de atuação → empresa anterior com prova → lista de competências fortes.",
                "Fixe as 3 competências mais relevantes ao cargo-alvo no topo do perfil (ex: Product Management, Product Discovery, Data Analysis).",
                "Em cada experiência use bullets no formato 'o que fiz + métrica + método/ferramenta + impacto no negócio' (ex: subi ativação rodando testes A/B no onboarding).",
                "Troque 'responsável por' por verbos de dono de produto: descobri, priorizei, validei, lancei, escalei, aumentei ativação/retenção/conversão.",
                "Troque TODOS os números dos exemplos pelos seus resultados reais antes de publicar — nunca cole métricas de exemplo no perfil."
            ],
            "ok": [
                "Adicione 1-2 casos de discovery-to-delivery no About mostrando problema → hipótese → experimento → métrica movida.",
                "Peça 2-3 recomendações de stakeholders (eng lead, designer, gestor) citando um lançamento ou métrica específica que você entregou."
            ],
            "strong": [
                "Transforme o perfil em portfólio: linke um teardown, um case de produto no Medium/Notion ou uma talk, provando senso de produto além do título do cargo."
            ]
        },
        "find_people": {
            "weak": [
                "No search do LinkedIn busque 'Product Recruiter' OR 'Tech Recruiter' + 'Product' e conecte com 15-20 por semana.",
                "Busque quem decide a contratação: 'Head of Product' OR 'VP of Product' OR 'Group Product Manager' nas empresas que você quer.",
                "Use o filtro 'Empresa atual' nas suas empresas-alvo (Nubank, iFood, QuintoAndar, Mercado Livre) + cargo 'Product Manager' e conecte com os pares.",
                "Busque recrutadores de produto por localização: 'recrutador produto' OR 'talent acquisition product' + sua cidade ou 'remoto'.",
                "Conecte com PMs seniores da sua vertical: ex 'Senior Product Manager fintech' ou 'Growth Product Manager marketplace'.",
                "Siga hiring managers e headhunters de produto, ative o sino e comente nos posts deles para virar rosto conhecido.",
                "Entre em comunidades de produto (PM3, Product Guru's, Cursos PM, grupos ProductLed) e conecte com quem posta vagas de PM."
            ],
            "ok": [
                "Conecte com quem interage nos posts de referências de produto (Marty Cagan, Melissa Perri, líderes BR) — audiência já qualificada em produto.",
                "Revise convites pendentes e conexões de meetups/eventos de produto para não deixar rede quente esfriar."
            ],
            "strong": [
                "Crie pesquisas salvas dos cargos-alvo de recrutador e hiring manager e revise semanalmente para conectar com gente nova antes das vagas abrirem."
            ]
        },
        "engage_insights": {
            "weak": [
                "Poste no mínimo 1x por semana sobre produto: um problema que você resolveu, uma decisão de priorização ou um resultado de experimento.",
                "Ideias de post: 'como priorizei o roadmap com RICE', 'um teste A/B que provou que eu estava errado', 'como escolhemos nossa métrica north-star'.",
                "Escreva um teardown de um produto que você admira (o que funciona no onboarding, o que você cortaria) — formato que engaja no nicho.",
                "Comente com profundidade em 3-5 posts de líderes de produto por dia (opinião ou contra-ponto, nunca 'ótimo post').",
                "Poste uma lição de discovery: uma entrevista com usuário que mudou o rumo da feature.",
                "Documente seu processo: como você conduz discovery, escreve PRD ou roda experimentos — recrutador enxerga senso de produto na prática.",
                "Uma vez por mês, poste um fracasso de produto e o aprendizado — vulnerabilidade gera alcance e credibilidade."
            ],
            "ok": [
                "Reaproveite conteúdo: transforme um comentário que rendeu debate em post próprio na semana seguinte.",
                "Poste sobre métricas de negócio que você moveu (ativação, retenção, conversão, churn) contando o 'como', sem expor números confidenciais."
            ],
            "strong": [
                "Crie uma série recorrente (ex: 'Discovery da semana' ou 'Métrica que ninguém olha') para virar referência em um tema específico de produto."
            ]
        },
        "build_relationships": {
            "weak": [
                "Template de conexão: 'Oi [nome], também atuo com produto em [vertical]. Curto seu conteúdo sobre [discovery/growth]. Bora trocar?'",
                "Template para recrutador de produto: 'Oi [nome], sou PM focado em [ativação/retenção] em [SaaS B2B]. Estou aberto a oportunidades de PM/Senior PM — posso te mandar meu perfil?'",
                "Responda DM de recrutador em menos de 24h, sempre com 1 métrica de impacto e seu formato (remoto/híbrido, PJ/CLT, pretensão).",
                "Depois de conectar com Head/GPM, mande um follow-up sem pedir vaga: comente algo específico do produto ou da empresa deles.",
                "Faça 5 mensagens de networking por semana pedindo 15 min de conversa sobre a área de produto da empresa (a conversa, não a vaga).",
                "Template pós-conversa/mentoria: 'Valeu pelo papo sobre [tema], apliquei [X] e deu [resultado] — te devo um café.'",
                "Peça indicação de forma direta: 'Vi a vaga de PM na [empresa]; como você atua lá, poderia me indicar ou me dizer com quem falo?'"
            ],
            "ok": [
                "Mantenha uma lista de 20 empresas-alvo e cultive 1 contato interno em cada com interações leves todo mês.",
                "Parabenize conexões por promoção ou mudança de empresa — porta de entrada natural para retomar a conversa."
            ],
            "strong": [
                "Vire ponte: apresente PMs e recrutadores da sua rede entre si — quem conecta pessoas é o primeiro lembrado quando abre uma vaga."
            ]
        }
    }
}

BUSINESS_TRACK = {
    "key": "business",
    "label": "Gestão de Negócios (Business Manager)",
    "badge": "Para Business Managers",
    "hero_sub": "Posicione seu perfil para recrutadores de vagas de gestão comercial, operações e P&L: headline, Sobre e experiências que vendem resultado de negócio, não só tarefas.",
    "roles": {
        "business-manager": {
            "label": "Business Manager",
            "role": "Business Manager",
            "keywords": [
                "p&l",
                "gestão comercial",
                "gtm",
                "forecasting",
                "negociação",
                "business analytics",
                "okrs"
            ],
            "headline_areas": "Gestão de P&L, Operações Comerciais & Crescimento de Receita",
            "headline_tech": "Forecasting · Negociação · Pricing · Salesforce · Excel/Power BI · OKRs"
        },
        "commercial-sales-manager": {
            "label": "Gerente Comercial / Sales Manager",
            "role": "Gerente Comercial",
            "keywords": [
                "vendas b2b",
                "gestão de pipeline",
                "forecasting",
                "negociação",
                "key accounts",
                "salesforce",
                "quota attainment",
                "atingimento de meta",
                "gestão de equipe de vendas"
            ],
            "headline_areas": "Vendas B2B, Gestão de Pipeline & Negociação Enterprise",
            "headline_tech": "Forecasting · Key Accounts · Pricing · CRM (Salesforce) · Excel/Power BI · Atingimento de Meta"
        },
        "operations-manager": {
            "label": "Operations Manager",
            "role": "Operations Manager",
            "keywords": [
                "gestão de operações",
                "s&op",
                "eficiência operacional",
                "kpis",
                "redução de custos",
                "processos",
                "lean",
                "gestão de equipe"
            ],
            "headline_areas": "Excelência Operacional, S&OP & Redução de Custos",
            "headline_tech": "Lean · Six Sigma · KPIs · Gestão de Processos · Excel/Power BI · Automação"
        },
        "business-development-manager": {
            "label": "Business Development Manager",
            "role": "Business Development Manager",
            "keywords": [
                "business development",
                "novos negócios",
                "parcerias",
                "gtm",
                "prospecção",
                "expansão",
                "deal-making"
            ],
            "headline_areas": "Novos Negócios, Parcerias Estratégicas & GTM",
            "headline_tech": "Prospecção · Negociação · Forecasting · Pipeline · CRM · Deal-making"
        },
        "strategy-bizops-manager": {
            "label": "Strategy / BizOps Manager",
            "role": "Strategy & Business Operations Manager",
            "keywords": [
                "estratégia",
                "bizops",
                "análise de dados",
                "okrs",
                "planejamento",
                "market sizing",
                "sql"
            ],
            "headline_areas": "Estratégia, Business Operations & Planejamento de Crescimento",
            "headline_tech": "OKRs · Forecasting · Market Sizing · SQL · Power BI · Excel"
        },
        "growth-expansion-manager": {
            "label": "Growth / Expansion Manager",
            "role": "Growth Manager",
            "keywords": [
                "growth",
                "cac",
                "ltv",
                "aquisição",
                "retenção",
                "funil",
                "experimentação",
                "gtm"
            ],
            "headline_areas": "Growth, Aquisição & Expansão de Mercado",
            "headline_tech": "CAC/LTV · Funil · Experimentação (A/B) · Retenção · GTM · Analytics"
        },
        "general-country-manager": {
            "label": "General Manager / Country Manager",
            "role": "General Manager",
            "keywords": [
                "general management",
                "p&l",
                "expansão",
                "liderança de time",
                "gtm",
                "country manager"
            ],
            "headline_areas": "Gestão de P&L, Operação de Unidade & Expansão de Mercado",
            "headline_tech": "GTM · Gestão de Time · Negociação · Forecasting · OKRs · Salesforce"
        }
    },
    "default_role": "business-manager",
    "headline": {
        "block2_label": "Áreas de atuação",
        "block3_label": "Competências & Ferramentas",
        "block3_concept": "competências, alavancas e ferramentas de negócio",
        "block3_hint": "competências, alavancas e ferramentas de negócio pelas quais você quer ser contactado, separadas com · (ex: P&L · GTM · Negociação · Forecasting · Salesforce · Excel/Power BI · OKRs)",
        "example": "Business Manager Sênior | Crescimento de Receita, GTM & Gestão de P&L | Negociação · Forecasting · Pricing · Salesforce · Excel/Power BI · OKRs"
    },
    "about_example": "Sou Business Manager e Gerente Comercial com 8+ anos de experiência liderando crescimento de receita, operações comerciais e gestão de P&L em empresas de tecnologia (SaaS B2B) e varejo. Na Norvexa, respondo por um P&L de R$ 120M/ano e por um time de 24 pessoas entre Vendas, Customer Success e Operações, com meta de crescer 35% em receita recorrente (ARR) ano a ano. Minha atuação cobre estratégia de GTM, construção e gestão de pipeline, forecasting mensal, negociação de contratos enterprise, pricing e eficiência operacional. Antes da Norvexa, atuei como Gerente Comercial no Grupo Maré (varejo e distribuição), onde estruturei a operação comercial de 3 novas praças, aumentei a margem de contribuição de 22% para 31% e reduzi o CAC em 28% ao redesenhar o funil de aquisição e a cadência de vendas. Minhas áreas mais fortes são Gestão de P&L, Estratégia de GTM, Vendas B2B/Enterprise, Forecasting & Gestão de Pipeline, Negociação, Pricing, Expansão de Mercado, S&OP, OKRs e Business Analytics (Salesforce, Excel e Power BI).",
    "about_guide": "Modelo: abertura (anos + foco) → empresa atual com escala (P&L, time, receita) → áreas de atuação → empresa anterior com prova (margem, CAC, expansão) → lista de competências fortes.",
    "about_metric_hint": "receita/faturamento, margem, CAC/LTV, pipeline, redução de custo, tamanho de P&L e de time.",
    "bullet_example": "Liderei a expansão comercial para 3 novas regiões com um playbook de GTM baseado em ICP, cadência outbound e parcerias de canal, gerando R$ 18M em novo pipeline e R$ 6,2M em receita nova no 1º ano, com CAC 24% abaixo da média da empresa.",
    "bullet_format": "O que foi feito + métricas de negócio em destaque (receita/faturamento, margem, CAC/LTV, pipeline, redução de custo) + alavanca/método usado (GTM, negociação, S&OP, pricing) + impacto no resultado (~3 linhas máx por bullet, máx 5 bullets por experiência)",
    "action_verb_examples": "Liderei, Negociei, Expandi, Aumentei (receita/margem), Reduzi (custo/CAC)…",
    "buzzword_fix": "Troque por alavancas de negócio, métricas e resultados concretos.",
    "persona": "Business Managers",
    "coach_persona": "coach de LinkedIn para Business Managers e líderes comerciais que querem mais inbound de recrutadores",
    "default_tone": "business",
    "seniority_options": [
        [
            "junior",
            "Analista"
        ],
        [
            "mid",
            "Coordenador"
        ],
        [
            "senior",
            "Gerente"
        ],
        [
            "lead",
            "Gerente Sênior"
        ],
        [
            "executive",
            "Head / Diretor / VP"
        ]
    ],
    "seniority_prefixes": {
        "junior": "",
        "mid": "",
        "senior": "Senior",
        "staff": "",
        "lead": "",
        "manager": "",
        "executive": ""
    },
    "ssi_tips": {
        "professional_brand": {
            "weak": [
                "Reescreva a headline no padrao: Posicao | Areas fortes | Alavancas (ex: \"Gerente Comercial | GTM, Expansao & P&L | Negociacao · Forecasting · Salesforce · Excel/Power BI\").",
                "Foto profissional + banner que comunique sua area (ex: \"Gestao de P&L, expansao comercial e operacoes\"), sem inventar numero.",
                "Estruture o Sobre: abertura (anos + foco) -> empresa atual com ESCALA (tamanho de P&L, faturamento, time) -> areas de atuacao -> empresa anterior com PROVA -> lista das competencias mais fortes.",
                "Fixe as 3 skills mais buscadas pelo cargo-alvo (ex: Gestao de P&L, Negociacao, Forecasting) no topo do perfil.",
                "Reescreva cada experiencia em bullets no formato \"o que fez + metrica + alavanca/ferramenta + impacto\" (ex: \"Reestruturei a operacao comercial da regiao Sul, elevando margem de contribuicao e reduzindo CAC via novo funil no Salesforce\").",
                "Troque jargao por resultado: em vez de \"responsavel pela area comercial\", escreva \"liderei P&L com time de N pessoas e meta de faturamento X\".",
                "Preencha Skills com termos que recrutador filtra (P&L, GTM, Forecasting, S&OP, OKRs, Salesforce, Power BI) e peca endossos aos pares.",
                "Troque TODOS os números dos exemplos pelos seus resultados reais antes de publicar — nunca cole métricas de exemplo no perfil."
            ],
            "ok": [
                "Use a secao Destaques/Midia para colar um case de negocio (deck de resultado, print de dashboard de pipeline/margem) como prova visual.",
                "Peca 2-3 recomendacoes de gestores e pares citando resultado concreto (margem, faturamento, expansao, reducao de custo)."
            ],
            "strong": [
                "Posicione-se em nicho (ex: \"Gerente de Expansao para varejo\" ou \"Business Manager de SaaS B2B\") e mantenha headline, banner, Sobre e Destaques contando a MESMA narrativa de valor para reforcar autoridade."
            ]
        },
        "find_people": {
            "weak": [
                "Busque recrutadores: \"Talent Acquisition\" OR \"Recrutador\" + area (ex: \"Talent Acquisition comercial varejo\", \"Recrutador gestao de negocios\").",
                "Busque o cargo-alvo e conecte com 10-20 pessoas/semana (ex: \"Gerente Comercial\", \"Business Manager\", \"Head de Operacoes\", \"BizOps Manager\").",
                "Conecte com headhunters de posicoes de lideranca: busque \"Executive Search\" OR \"Headhunter\" + \"comercial\" OR \"GTM\" OR \"operacoes\".",
                "Siga e conecte com decisores das empresas-alvo: \"Diretor Comercial\" OR \"VP de Vendas\" OR \"Country Manager\" + [empresa].",
                "Use o filtro \"Empresa atual\" para achar quem ja ocupa seu cargo-alvo nas empresas onde voce quer entrar, e conecte com essas pessoas.",
                "Siga hashtags e entre em grupos do nicho (#GestaoComercial #GTM #Vendas #Operacoes #GestaoDeNegocios) para o algoritmo passar a sugerir as pessoas certas.",
                "Personalize todo convite (veja os templates de relacionamento) - convite sem nota tem taxa de aceite bem menor."
            ],
            "ok": [
                "Conecte com pares de outras empresas do setor para trocar benchmark de meta, comissao e estrutura de time - eles indicam vagas.",
                "Ative \"Aberto a oportunidades\" (visivel so para recrutadores) marcando os cargos de gestao comercial/operacoes/BizOps/expansao."
            ],
            "strong": [
                "Mapeie os ~20 hiring managers e headhunters mais relevantes do seu setor e mantenha relacionamento ativo com cada um, nao apenas a conexao fria."
            ]
        },
        "engage_insights": {
            "weak": [
                "Poste pelo menos 1x por semana sobre gestão de negócios (comercial, operações, P&L, GTM): cases resolvidos, método por trás e sua leitura de mercado.",
                "Ideia de post: um problema comercial ou operacional que voce resolveu e o raciocinio por tras, sem expor dado confidencial.",
                "Post de alavanca de P&L: como voce melhorou margem, reduziu CAC ou destravou pipeline - foco no metodo, nao no numero exato.",
                "Comente com opiniao real em posts de lideres comerciais e de mercado (analise, nao so \"otimo post!\").",
                "Post de bastidor de gestao: como voce monta forecast, roda o S&OP ou prioriza a operacao com OKRs.",
                "Compartilhe uma tendencia do setor (consolidacao de mercado, novo canal de GTM, mudanca de comissionamento) com a sua leitura.",
                "Use 3-5 hashtags do nicho (#GestaoComercial #GTM #GestaoDeNegocios #Operacoes #Vendas) para ampliar o alcance."
            ],
            "ok": [
                "Publique enquete sobre um dilema de gestao (ex: \"Meta por regiao ou por produto?\") para puxar comentarios e reach.",
                "Reaproveite um case em carrossel: contexto -> alavancas usadas -> resultado -> aprendizado."
            ],
            "strong": [
                "Crie uma linha editorial fixa (ex: toda terca um insight de P&L/GTM) para virar referencia no tema e alimentar o algoritmo com consistencia."
            ]
        },
        "build_relationships": {
            "weak": [
                "Template de convite: \"Oi [nome], vi que voce lidera [comercial/operacoes] na [empresa]. Tambem atuo com gestao de negocios (P&L, GTM). Vamos conectar!\"",
                "Template para recrutador: \"Oi [nome], estou aberto a posicoes de Gerente Comercial/Business Manager. Tenho experiencia em P&L e expansao. Faz sentido conversarmos?\"",
                "Responda DMs de recrutadores em menos de 24h.",
                "Depois de conectar, mande uma mensagem de valor (comente algo do trabalho da pessoa) antes de pedir qualquer coisa.",
                "Interaja com o conteudo dos hiring managers-alvo por ~2 semanas antes de puxar conversa - isso aquece o relacionamento.",
                "Apos entrevista ou call, envie follow-up agradecendo e reforcando 1 resultado seu relevante para a vaga.",
                "Peca apresentacoes de segundo grau: \"Vi que voce conhece [nome] da [empresa], poderia me apresentar?\""
            ],
            "ok": [
                "Faca check-ins trimestrais com contatos-chave (ex: \"Como foi o fechamento do trimestre ai?\") para manter a rede quente.",
                "Ofereca ajuda antes de pedir: indique um candidato, compartilhe um benchmark de mercado ou um contato util."
            ],
            "strong": [
                "Transforme conexoes em conversas reais marcando cafes/calls de 20 min com decisores e headhunters do setor, mantendo um CRM simples do seu networking."
            ]
        }
    }
}

DATA_TRACK = {
    "key": "data",
    "label": "Dados (Data / Analytics)",
    "badge": "Para profissionais de Dados",
    "hero_sub": "Posicione seu perfil de dados para atrair recrutadores: headline, Sobre e experiências que provam impacto — modelagem, pipelines e dashboards com métrica, não só lista de ferramentas.",
    "roles": {
        "data-analyst": {
            "label": "Data Analyst",
            "role": "Data Analyst",
            "keywords": [
                "sql",
                "python",
                "power bi",
                "tableau",
                "excel",
                "a/b testing",
                "estatística",
                "data storytelling",
                "dashboards",
                "stakeholder management"
            ],
            "headline_areas": "Data Analysis, Dashboards & Business Insights",
            "headline_tech": "SQL · Python · Power BI · Tableau · A/B Testing · Data Storytelling"
        },
        "analytics-engineer": {
            "label": "Analytics Engineer",
            "role": "Analytics Engineer",
            "keywords": [
                "dbt",
                "sql",
                "data modeling",
                "bigquery",
                "snowflake",
                "looker",
                "git",
                "data quality",
                "airflow",
                "semantic layer"
            ],
            "headline_areas": "Data Modeling, Analytics Layer & Data Quality",
            "headline_tech": "dbt · SQL · BigQuery · Snowflake · Looker · Data Modeling"
        },
        "data-engineer": {
            "label": "Data Engineer",
            "role": "Data Engineer",
            "keywords": [
                "python",
                "sql",
                "airflow",
                "spark",
                "kafka",
                "dbt",
                "lakehouse",
                "gcp",
                "aws",
                "terraform"
            ],
            "headline_areas": "Data Pipelines, Platform & Reliability",
            "headline_tech": "Python · SQL · Spark · Airflow · Kafka · GCP/AWS"
        },
        "bi-analyst": {
            "label": "BI Analyst",
            "role": "Business Intelligence Analyst",
            "keywords": [
                "power bi",
                "tableau",
                "looker",
                "sql",
                "dax",
                "data visualization",
                "kpis",
                "dashboards",
                "self-service bi",
                "data storytelling"
            ],
            "headline_areas": "Business Intelligence, Data Viz & KPIs",
            "headline_tech": "Power BI · Tableau · SQL · DAX · Looker · Data Viz"
        },
        "data-scientist": {
            "label": "Data Scientist",
            "role": "Data Scientist",
            "keywords": [
                "python",
                "machine learning",
                "sql",
                "estatística",
                "experimentation",
                "scikit-learn",
                "forecasting",
                "a/b testing",
                "nlp",
                "mlops"
            ],
            "headline_areas": "Machine Learning, Experimentation & Predictive Modeling",
            "headline_tech": "Python · Machine Learning · SQL · Statistics · scikit-learn · Experimentation"
        }
    },
    "default_role": "data-analyst",
    "headline": {
        "block2_label": "Áreas fortes em dados",
        "block3_label": "Stack & Ferramentas",
        "block3_concept": "linguagens, stack e ferramentas de dados",
        "block3_hint": "linguagens, stack e ferramentas de dados pelas quais você quer ser contactado, separadas com · (ex: SQL · Python · dbt · BigQuery · Airflow · Power BI). Coloque o título EXATO do cargo no 1º bloco — recrutador de dados busca por string",
        "example": "Senior Analytics Engineer | Data Modeling, Analytics Layer & Data Quality | dbt · SQL · BigQuery · Snowflake · Looker · Airflow"
    },
    "about_example": "I'm an Analytics Engineer and Data Analyst with 6+ years turning raw data into business decisions across marketplaces and digital products. I currently work inside a Growth squad, where I model the analytics layer that powers the team's dashboards and experiments. I built and maintain around 120 dbt models on BigQuery, covered the critical tables with data-quality tests, and cut dashboard refresh time from 40 to 8 minutes, freeing the analytics team to answer business questions instead of chasing data. Earlier, as a Data Analyst, I designed the A/B tests for a repurchase journey that lifted conversion by 18% and built the segmentation tags that marketing and product still use today. Day to day I work with advanced SQL, Python, dbt, BigQuery, Airflow, and Tableau, always tying data modeling to impact: dashboard adoption, experiment lift, and data reliability. My strongest areas are Data Modeling, Analytics Engineering, Data Quality, A/B Experimentation, SQL, dbt, and data visualization. I'm open to Analytics Engineering and Data Analytics roles, feel free to reach out.",
    "about_guide": "Modelo: 1ª linha rica em palavra-chave (cargo + stack + domínio, pois só ~300 caracteres aparecem antes do 'ver mais') → foco atual com escala → stack e áreas de atuação → conquista com número → CTA (aberto a conversar).",
    "about_metric_hint": "volume processado (linhas/TB), nº de pipelines ou modelos dbt, redução de tempo de query/atualização, adoção de dashboard, uplift de teste A/B, SLA/freshness de dados, redução de custo de warehouse, % de automação de ETL.",
    "bullet_example": "Built ~120 dbt models on BigQuery with data-quality tests and a semantic layer, cutting dashboard refresh time from 40 to 8 minutes and unlocking self-service for 6 squads.",
    "bullet_format": "verbo de ação + ferramenta/método (SQL, dbt, Airflow, Spark, teste A/B) + escala/escopo + resultado quantificado + impacto no negócio (~3 linhas máx por bullet, máx 5 bullets por experiência).",
    "action_verb_examples": "Modelei, Construí, Automatizei, Migrei, Otimizei, Reduzi (tempo de query/custo), Escalei…",
    "buzzword_fix": "Troque por stack, camadas de dados e métricas de impacto concretas.",
    "persona": "profissionais de Dados",
    "coach_persona": "coach de LinkedIn para profissionais de Dados (Data Analytics, Analytics Engineering e Data Engineering) que querem mais inbound de recrutadores",
    "default_tone": "data",
    "seniority_options": [
        ("junior", "Junior / Analista Jr"),
        ("mid", "Pleno"),
        ("senior", "Senior"),
        ("lead", "Lead / Staff"),
        ("executive", "Head / Coordenador de Dados")
    ],
    "seniority_prefixes": {
        "junior": "Junior",
        "mid": "",
        "senior": "Senior",
        "staff": "Staff",
        "lead": "Lead",
        "manager": "",
        "executive": ""
    },
    "ssi_tips": {
        "professional_brand": {
            "weak": [
                "Reescreva a headline no padrão de 3 blocos: Cargo | Áreas fortes | Stack — ex: 'Senior Analytics Engineer | Modelagem de Dados, Camada Analítica & Data Quality | dbt · SQL · BigQuery · Looker · Airflow'. Coloque o título EXATO do cargo no 1º bloco: recrutador de dados busca por string.",
                "No 3º bloco liste a stack pela qual quer ser contactado: Data Analyst → SQL · Python · Power BI/Tableau; Analytics Engineer → dbt · SQL · BigQuery/Snowflake; Data Engineer → Python · Spark · Airflow · GCP/AWS.",
                "Reescreva o About com a 1ª linha rica em palavra-chave (cargo + stack + domínio) — só os ~300 primeiros caracteres aparecem antes do 'ver mais'. Nada de 'profissional apaixonado por tecnologia'.",
                "Estruture o About: 1ª linha keyword → foco atual com escala → stack e áreas → conquista com número → CTA (aberto a conversar).",
                "Coloque foto profissional e um banner que comunique sua área (ex: 'Analytics Engineering · dbt · BigQuery').",
                "Preencha a Featured: um dashboard público, um repositório no GitHub (dbt/SQL), um artigo técnico ou um certificado.",
                "Fixe as 3 skills mais buscadas para o cargo-alvo (ex: SQL, dbt, Data Modeling) no topo do perfil.",
                "Troque TODOS os números dos exemplos pelos seus resultados reais antes de publicar — nunca cole métrica de exemplo no perfil."
            ],
            "ok": [
                "Adicione 1-2 provas concretas no About: um modelo de dados que você desenhou, um dashboard que virou fonte de verdade, um teste A/B que mudou uma decisão.",
                "Peça 2-3 recomendações de gestor/PM/eng citando um número que você moveu (adoção de dashboard, redução de tempo de query, uplift de experimento)."
            ],
            "strong": [
                "Transforme o perfil em portfólio: linke um projeto dbt no GitHub, um dashboard público ou um post técnico, provando senso de dados além do título do cargo."
            ]
        },
        "find_people": {
            "weak": [
                "Rede fraca trava seu inbound: recrutador de dados só te acha se o perfil tiver título + ferramentas escritos e conexões na área — comece adicionando 10-20 pessoas de dados por semana.",
                "Busque recrutadores com Boolean: '\"Recruiter\" OR \"Talent Acquisition\" AND (\"Data\" OR \"Analytics Engineering\" OR \"Data Engineering\")' e conecte com nota personalizada.",
                "Busque o cargo-alvo exato ('Analytics Engineer', 'Data Engineer', 'Data Analyst') nas empresas onde você quer entrar e conecte com os pares.",
                "Entre na comunidade Data Hackers (maior comunidade de dados do Brasil, Slack com ~37k profissionais) e conecte com quem publica vaga.",
                "Entre no dbt Community Slack (~66k) e no DataTalks.Club — hubs globais de Analytics/Data Engineering com canais de vaga.",
                "Ative o #OpenToWork (visível só para recrutadores) marcando os cargos de dados que você quer.",
                "Siga páginas das empresas-alvo e criadores de dados (Téo Calvo, EstaTiDados, Jornada de Dados) e comente nos posts — o algoritmo passa a te sugerir para a rede certa."
            ],
            "ok": [
                "Conecte com quem interage nos posts de referências de dados — audiência já qualificada na sua área.",
                "Revise convites pendentes e contatos de meetups/eventos de dados (ex: encontros do Data Hackers) para não deixar rede quente esfriar."
            ],
            "strong": [
                "Crie buscas salvas dos cargos de recrutador e de decisor de dados das empresas-alvo e revise semanalmente para conectar antes de as vagas abrirem."
            ]
        },
        "engage_insights": {
            "weak": [
                "Você quase não posta — o algoritmo não mostra seu perfil para recrutador de dados. Publique no mínimo 1x por semana sobre dados.",
                "Carrossel/PDF é o formato que mais engaja no LinkedIn: monte 'um insight por slide' (uma dica de SQL, um passo de modelagem) — cada slide vira print compartilhável.",
                "Ideias que funcionam em dados: um truque de SQL (window function, CTE), um walkthrough de modelo dbt (staging → marts), um teardown de dashboard (antes/depois).",
                "Conte uma war-story de pipeline: 'a pipeline quebrou às 3h e o que eu mudei' — contexto → o que fiz → resultado. Específico e humano gera confiança.",
                "Compare ferramentas com a sua opinião: Snowflake vs Databricks, Airflow vs Dagster, Power BI vs Tableau, DuckDB para dev local.",
                "Comente com profundidade em 3-5 posts de líderes de dados por dia (análise ou contraponto, nunca 'ótimo post').",
                "Use 1-3 hashtags de nicho (#DataEngineering #AnalyticsEngineering #dbt #SQL #Analytics) — desde 2024 hashtag não serve mais para 'seguir tópico', é só sinal de categorização; não exagere."
            ],
            "ok": [
                "Suba para 2-3 posts por semana no MESMO tema (ex: Analytics Engineering) — consistência num nicho cria vantagem de distribuição ao longo do tempo.",
                "Evite isca de engajamento ('comente SIM se…') — hoje é detectada e penalizada; foque em conteúdo que gera comentário e tempo de leitura reais."
            ],
            "strong": [
                "Crie uma série recorrente (ex: 'Dica de SQL da semana' ou 'Modelo dbt que salvou meu time') para virar referência num tema específico de dados."
            ]
        },
        "build_relationships": {
            "weak": [
                "Você adiciona pessoas mas não conversa — conexão parada não vira contato. Mande mensagem depois de conectar.",
                "Template de convite: 'Oi [nome], também atuo com dados (Analytics Engineering / Data Analytics). Curti seu conteúdo sobre [dbt/modelagem]. Bora trocar?'",
                "Template para recrutador: 'Oi [nome], sou Analytics Engineer com stack em SQL, dbt e BigQuery. Estou aberto a oportunidades — posso te mandar meu perfil?'",
                "Responda DM de recrutador em menos de 24h, sempre com 1 métrica de impacto e seu formato (remoto/híbrido, PJ/CLT, pretensão).",
                "Depois de conectar com um líder de dados (Head/Coordenador/Staff), mande follow-up sem pedir vaga: comente algo específico do time ou do stack deles.",
                "Reative ex-colegas de dados e gente de bootcamp/MBA: 'Oi, faz tempo! Estou aberto a oportunidades em Analytics Engineering.'",
                "Participe de grupos e eventos de dados (Data Hackers, meetups locais, comunidade do dbt) e interaja nos posts — relacionamento aquece antes da vaga."
            ],
            "ok": [
                "Foque no follow-up com recrutadores de dados que já te adicionaram — reserve 30 min/semana para responder pendências.",
                "Parabenize conexões por promoção ou mudança de empresa — porta de entrada natural para retomar a conversa."
            ],
            "strong": [
                "Vire ponte: apresente profissionais de dados e recrutadores da sua rede entre si — quem conecta pessoas é o primeiro lembrado quando abre uma vaga."
            ]
        }
    }
}
