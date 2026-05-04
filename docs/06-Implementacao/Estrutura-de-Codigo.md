# Estrutura de Código

Organização recomendada para o repositório quando começar a implementação.

---

## Objetivo

Manter o projeto fácil de evoluir e fácil de trocar APIs no futuro.

Regra principal:

> agentes não devem depender diretamente de um provedor específico.

O agente pede uma capacidade. O roteador escolhe o modelo.

---

## Estrutura Recomendada

```text
jarvis/
  server/
    app/
      main.py
      config.py
      schemas/                  # Modelos Pydantic compartilhados (request/response)
        commands.py
        responses.py
      middleware/               # Auth (JARVIS_API_KEY), rate limit, validação
        auth.py
      orchestrator/
        graph.py
        state.py
        router.py
      agents/
        code_agent.py
        automation_agent.py
        infra_agent.py
        research_agent.py
        voice_agent.py
        memory_agent.py
      providers/
        litellm_client.py
        model_registry.py
      tools/
        ssh_tool.py
        n8n_tool.py
        postgres_tool.py
        filesystem_tool.py
      observability/
        langsmith.py            # Opcional — requer LANGSMITH_API_KEY
        token_logger.py
        cost_guard.py
      memory/
        memory_palace.py
        schemas.py
        append_only_store.py
      api/
        commands.py
        health.py
    tests/
      unit/                     # Testes isolados por módulo
      integration/              # Testes com dependências reais (DB, SSH)
    alembic/                    # Migrations do PostgreSQL
    alembic.ini
    Dockerfile
    docker-compose.yml
    pyproject.toml              # Gestão de dependências (ou requirements.txt)
    .env.example
  client/
    voice/
      wake_word.py
      stt.py
      tts.py
      jarvis_client.py
      requirements.txt          # Deps separadas do server
  workflows/
    n8n/
      exports/                  # JSON dos workflows versionados
      README.md
  scripts/
    maintenance/
    deploy/
  docs/
```

---

## Camadas

| Camada | Responsabilidade |
|--------|------------------|
| `api` | Receber comandos do notebook, celular e n8n |
| `schemas` | Modelos Pydantic compartilhados entre API e agentes |
| `middleware` | Autenticação via `JARVIS_API_KEY`, rate limit, validação de entrada |
| `orchestrator` | LangGraph, estado, classificação e decisão |
| `agents` | Especialistas por tipo de tarefa |
| `providers` | LiteLLM e registro de modelos |
| `tools` | SSH, n8n, PostgreSQL, filesystem, HTTP |
| `observability` | Tokens, custos, traces, limites (LangSmith opcional) |
| `memory` | Escrita append-only no MEMORY_PALACE.md e memória operacional |
| `alembic` | Migrations versionadas do PostgreSQL |
| `client/voice` | Wake word, STT, TTS e chamada ao servidor |
| `workflows/n8n` | Export dos workflows versionados em JSON |

---

## Variáveis de Ambiente

```env
JARVIS_API_KEY=
DATABASE_URL=postgresql://jarvis:jarvis@postgres:5432/jarvis
REDIS_URL=redis://redis:6379/0

ANTHROPIC_API_KEY=
OPENAI_API_KEY=
GEMINI_API_KEY=
GROQ_API_KEY=

LITELLM_BASE_URL=http://litellm:4000
LANGSMITH_API_KEY=
LANGSMITH_PROJECT=superarquitetura-ia

MODEL_ORCHESTRATOR=gemini-flash
MODEL_CODE=claude-sonnet
MODEL_RESEARCH=gemini-pro
MODEL_FAST=gemini-flash

MAX_DAILY_COST_USD=1.50
MAX_MONTHLY_COST_USD=12.00
```

---

## MVP Técnico

Primeira versão útil:

1. API `POST /commands`.
2. Orquestrador LangGraph simples.
3. Agente de automação.
4. Integração LiteLLM.
5. Logging de tokens/custo.
6. Um workflow n8n acionado por webhook.
7. Cliente de voz chamando a API.

Depois:

- agente de código;
- agente de infraestrutura;
- memória persistente;
- dashboards Grafana;
- interface visual.
