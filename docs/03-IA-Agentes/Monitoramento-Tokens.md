# Monitoramento de Tokens

Controle de tokens, custos, latência e qualidade das chamadas de IA.

---

## Decisão Principal

O sistema precisa saber, em tempo quase real:

- quantos tokens foram usados;
- qual modelo foi chamado;
- qual agente chamou;
- quanto custou;
- quanto demorou;
- se houve fallback;
- se a resposta resolveu a tarefa.

Ferramentas principais:

- **LangSmith** para traces do LangGraph;
- **LiteLLM** para custos por provedor/modelo;
- **PostgreSQL** para histórico próprio;
- **Grafana** para dashboard local.

---

## Estimativa Atual de Custo

Premissa discutida:

- 15 mil tokens por chamada;
- 20 a 50 chamadas por dia;
- orquestrador usando modelo barato quando possível;
- agentes fortes apenas para tarefas difíceis.

Estimativa mensal:

| Cenário | Chamadas/dia | Perfil | Estimativa |
|---------|--------------|--------|------------|
| Leve | 20 | Maioria Gemini Flash | R$ 12 a R$ 20/mês |
| Médio | 35 | Flash + alguns agentes fortes | R$ 20 a R$ 30/mês |
| Alto | 50 | Mais uso de Sonnet/Pro | R$ 30 a R$ 40+/mês |

Esses valores são estimativas operacionais. O número real deve vir do LiteLLM/LangSmith.

---

## Métricas Obrigatórias

| Métrica | Origem | Uso |
|---------|--------|-----|
| `input_tokens` | LiteLLM/LangSmith | Custo e controle de contexto |
| `output_tokens` | LiteLLM/LangSmith | Custo e tamanho da resposta |
| `cost_usd` | LiteLLM | Custo por chamada |
| `latency_ms` | API Gateway | Performance |
| `model` | Orquestrador | Comparar provedores |
| `agent` | Orquestrador | Saber qual agente gasta mais |
| `fallback_used` | LiteLLM | Detectar instabilidade |
| `success` | Orquestrador | Qualidade operacional |

---

## Limites Recomendados

```env
MAX_DAILY_COST_USD=1.50
MAX_MONTHLY_COST_USD=12.00
DEFAULT_MAX_INPUT_TOKENS=15000
DEFAULT_MAX_OUTPUT_TOKENS=2000
WARN_COST_PERCENT=80
BLOCK_COST_PERCENT=100
```

Quando bater 80% do limite, o sistema deve avisar.

Quando bater 100%, o sistema deve:

- bloquear tarefas não essenciais;
- permitir apenas comandos administrativos;
- pedir confirmação explícita para usar modelo caro.

---

## Dashboard Inicial

Painéis mínimos no Grafana:

- custo hoje;
- custo no mês;
- chamadas por agente;
- chamadas por modelo;
- tokens por hora;
- taxa de erro por provedor;
- fallback por provedor;
- latência média por modelo.

---

## Próximo Passo

Implementar logging padrão em todas as chamadas do orquestrador:

```json
{
  "request_id": "uuid",
  "agent": "automation_agent",
  "model": "gemini-flash",
  "input_tokens": 12000,
  "output_tokens": 900,
  "cost_usd": 0.002,
  "latency_ms": 1800,
  "success": true
}
```
