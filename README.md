# TriageAI — Triagem Inteligente de E-mails com IA

> **Solução Full Stack de automação e triagem inteligente de e-mails corporativos — combinando NLP clássico (NLTK) e IA Generativa (Groq / LLaMA) com saídas JSON estritas e dashboard de telemetria em tempo real.**

🌐 **Demo Online (Produção):** [https://triage-ai-pxyg.onrender.com](https://triage-ai-pxyg.onrender.com)

[![TriageAI CI](https://github.com/TacioMoreira25/triage-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/TacioMoreira25/triage-ai/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python_3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Groq](https://img.shields.io/badge/Groq_API_(LLaMA)-F55036?style=for-the-badge&logo=openai&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Render](https://img.shields.io/badge/Deploy-Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)

---

## Sobre o Projeto

Desenvolvido para resolver o gargalo operacional de triagem manual de comunicações corporativas, o **TriageAI** recebe texto livre ou arquivos (`.pdf` / `.txt`), classifica automaticamente a intenção e sugere uma resposta pronta:
- **Produtivo:** Mensagens que exigem ação imediata (ex: suporte técnico, reembolso, incidentes).
- **Improdutivo:** Mensagens informativas ou sociais (ex: agradecimentos, confirmações simples).

---

## Arquitetura & Pipeline Híbrido (NLP + LLM)

Estruturado em **Clean Architecture** (*Application Factory* + *Service Layer*):

```mermaid
flowchart LR
    Input["Input do Usuário\n(Texto / PDF / TXT)"] --> Val["Validação de Conflito\n& Extrator PyPDF2"]
    Val --> NLP["Pré-processamento NLP\n(NLTK: Sanitização & Limpeza)"]
    NLP --> LLM["Groq API (LLaMA)\nStructured JSON Output"]
    LLM --> Resp["Classificação + Sugestão\nde Resposta"]
    LLM -.-> Metrics["Dashboard de Telemetria\n(Latência, Tokens & Erros)"]
```

---

## Decisões Técnicas & Trade-offs

| Desafio Técnico | Decisão Adotada | Por que esta escolha (Trade-off)? |
| :--- | :--- | :--- |
| **Alucinações de formato** quebrando o parser da aplicação | **Structured Outputs (JSON estrito)** | Garante contrato determinístico e tipado entre a resposta da LLM e o backend Flask, eliminando falhas de parsing em produção. |
| **Custo de tokens e latência** em textos longos ou ruidosos | **Pipeline híbrido com NLTK antes da LLM** | Remove ruído estrutural e sanitiza entradas antes da inferência, reduzindo tokens enviados e tempo de resposta. |
| **Visibilidade operacional** do uso de IA | **Dashboard Técnico Nativo** | Expõe em tempo real latência de inferência, consumo de tokens e taxa de erro HTTP, facilitando auditoria de performance. |
| **Acoplamento** entre rotas HTTP e provedor de IA | **Application Factory + Service Layer** | Isola a integração da Groq API em camada dedicada, permitindo trocar de provedor/modelo sem alterar controladores. |

---

## Funcionalidades Principais

1. **Processamento Híbrido:** Suporte a upload de arquivos (`.pdf`, `.txt`) e colagem direta de texto.
2. **Upload Simulado:** Modo de demonstração rápida para testar o fluxo sem precisar de arquivos locais.
3. **Prevenção de Conflitos:** Validação inteligente entre entradas simultâneas de texto e arquivo.
4. **Dashboard de Telemetria:** Acompanhamento em tempo real de latência e consumo de tokens.

---

## Instalação e Execução Local

### 1. Clonar o repositório
```bash
git clone https://github.com/TacioMoreira25/triage-ai.git
cd triage-ai
```

### 2. Criar ambiente virtual e instalar dependências
```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configurar chave da Groq API
Obtenha sua chave gratuita em [console.groq.com/keys](https://console.groq.com/keys) e crie um arquivo `.env` na raiz:
```env
GROQ_API_KEY=gsk_sua_chave_aqui
FLASK_ENV=development
```

### 4. Executar
```bash
python3 run.py
```
Acesse localmente em: `http://127.0.0.1:5000`

### 5. Executar com Docker
```bash
docker build -t triage-ai .
docker run -p 5000:5000 --env-file .env triage-ai
```

## Testes Automatizados
Os testes unitários e de rotas validam a limpeza NLP, o contrato JSON estrito (com mock da Groq API) e os endpoints HTTP:
```bash
pip install -r requirements-dev.txt
pytest -v
```

---

## Estrutura do Projeto

```text
triage-ai/
├── .github/workflows/ci.yml  # Pipeline CI (pytest)
├── app/
│   ├── routes/               # Blueprints (Rotas HTTP)
│   ├── services/             # Lógica de IA (Groq) e leitura de arquivos
│   ├── static/               # CSS, JS e Assets
│   ├── templates/            # HTML (Jinja2 + Tailwind)
│   └── utils/                # Sanitização e limpeza NLP (NLTK)
├── tests/                    # Testes automatizados (pytest)
├── Dockerfile                # Imagem containerizada da aplicação
├── .dockerignore
├── config.py                 # Configurações por ambiente
├── requirements.txt          # Dependências de produção
├── requirements-dev.txt      # Dependências de desenvolvimento e testes
└── run.py                    # Entry point
```
