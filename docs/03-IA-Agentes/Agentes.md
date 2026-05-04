# Agentes

Define os agentes especializados do sistema Jarvis e como eles se conectam ao orquestrador.

---

## Decisão Principal

O sistema não deve ter uma única IA fazendo tudo.

A arquitetura correta é:

```
Usuário
  ↓
Orquestrador LangGraph
  ↓
Agente especializado
  ↓
Modelo/API adequada + ferramenta adequada
  ↓
Resultado validado
```

O orquestrador decide. Os agentes executam.

---

## Agentes Prioritários

| Agente | Função | Ferramentas | Modelo preferido |
|--------|--------|-------------|------------------|
| **Agente de Código** | Criar scripts, revisar código, gerar automações e ajustar workflows n8n | Git, SSH, filesystem, n8n API | Claude Sonnet / Gemini Pro |
| **Agente de Automação** | Criar e acionar workflows, webhooks, cron jobs e integrações | n8n, HTTP, PostgreSQL | Gemini Flash / GPT mini |
| **Agente de Infraestrutura** | Verificar PCs, containers, rede, logs, backups e deploys | SSH, Docker, Prometheus | Claude Sonnet quando risco alto; Flash para consulta |
| **Agente de Pesquisa** | Buscar informação externa e resumir | APIs web, RSS, buscadores | Gemini Pro / GPT |
| **Agente de Voz** | Interpretar comandos vindos do cliente de voz e formatar respostas faladas | STT/TTS, API Jarvis | Gemini Flash |
| **Agente de Memória** | Salvar histórico, preferências, fatos e contexto útil | PostgreSQL, embeddings futuros | Modelo barato + banco |

---

## Responsabilidade do Orquestrador

O orquestrador deve:

- classificar a intenção do comando;
- escolher o agente correto;
- escolher o modelo correto;
- decidir se precisa confirmar com o usuário;
- controlar custo e limite de tokens;
- registrar trace, latência, tokens e resultado;
- aplicar fallback se um modelo/API falhar.

---

## Agente de Código

Primeiro agente a construir depois do orquestrador mínimo.

Foco:

- scripts Bash/Python;
- automações n8n;
- pequenos serviços API;
- diagnóstico de erro em logs;
- geração de `docker-compose.yml`;
- tarefas de manutenção nos servidores.

Regras:

- nunca executar ação destrutiva sem confirmação;
- sempre gerar plano antes de alterar infraestrutura;
- retornar diff ou resumo técnico quando mexer em código;
- preferir scripts versionados em uma pasta própria no servidor.

---

## Comunicação Entre Agentes

Formato recomendado de mensagem interna:

```json
{
  "request_id": "uuid",
  "user_command": "texto original",
  "intent": "automation | code | infra | research | voice | memory",
  "risk": "low | medium | high",
  "agent": "code_agent",
  "model": "claude-sonnet",
  "tools": ["ssh", "n8n"],
  "requires_confirmation": true,
  "budget": {
    "max_input_tokens": 15000,
    "max_cost_usd": 0.05
  }
}
```

---

## Próximo Passo

Criar o esqueleto de código com:

- `server/orchestrator`;
- `server/agents`;
- `server/providers`;
- `server/tools`;
- `server/observability`;
- `client/voice`.

Ver [[06-Implementacao/Estrutura-de-Codigo|Estrutura-de-Codigo]].

---

## Memória Histórica

O agente de memória deve diferenciar:

- fatos e decisões importantes → [[07-Memoria/MEMORY_PALACE|MEMORY_PALACE]]
- histórico operacional e execuções → PostgreSQL
- busca semântica futura → embeddings/vector DB

Regra: o `MEMORY_PALACE.md` é append-only. Agentes podem propor ou acrescentar novos registros ao final, mas não devem editar registros antigos.
