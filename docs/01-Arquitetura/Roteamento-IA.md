# Roteamento de IA

Define qual modelo executa cada tipo de tarefa e como funciona o fallback entre provedores.

---

## Provedores Disponíveis

| Provedor               | Modelos              | Custo                | Uso ideal                                |
| ---------------------- | -------------------- | -------------------- | ---------------------------------------- |
| **Claude** (Anthropic) | Sonnet, Haiku        | Pago                 | Raciocínio pesado, código, arquitetura   |
| **GPT** (OpenAI)       | GPT-4o, GPT-4o-mini  | Pago                 | Multimodal, conversação, visão           |
| **Gemini** (Google)    | Flash, Pro           | Gratuito com limites | Tarefas rápidas, classificação           |
| **Qwen** (Alibaba)     | Qwen2.5              | Gratuito com limites | Tarefas simples, fallback leve           |
| **Groq**               | Llama, Qwen via Groq | Gratuito com limites | Respostas ultra-rápidas, tarefas simples |

---

## Separação de Responsabilidades

| Tipo de tarefa | Modelo primário | Motivo |
|----------------|----------------|--------|
| Orquestração / decisão de agente | Gemini Flash | Barato, rápido e suficiente para roteamento estruturado |
| Geração de spec (requirements → tasks) | Claude Sonnet | Raciocínio estruturado |
| Execução de código / scripts | Claude Sonnet | Melhor para código |
| Análise de comando simples | Gemini Flash | Leve, barato e bom para classificação |
| Classificação de intenção | Gemini Flash | Leve, gratuito |
| Consultas conversacionais | GPT-4o-mini | Multimodal, fluente |
| Pesquisa e síntese | Gemini Pro | Melhor contexto e qualidade que modelos muito baratos |
| Fallback geral | Qwen2.5 | Gratuito, confiável |

O orquestrador prioriza assertividade. Velocidade extrema só é prioridade em comandos simples e de baixo risco.

---

## Lógica de Fallback

Quando um provedor falha (limite de tokens, erro, indisponibilidade), o sistema tenta o próximo na cadeia.

### Cadeia para tarefas pesadas (código, spec, arquitetura)
```
Claude Sonnet
      ↓ (falha)
Gemini Pro
      ↓ (falha)
GPT-4o / GPT equivalente
      ↓ (falha)
Qwen2.5
```

### Cadeia para tarefas leves (classificação, consultas rápidas)
```
Gemini Flash
      ↓ (falha)
Groq (Llama/Qwen)
      ↓ (falha)
Qwen2.5
```

### Cadeia do orquestrador
```
Gemini Flash
      ↓ (falha ou baixa confiança)
Gemini Pro
      ↓ (falha)
Claude Sonnet
```

---

## Configuração Centralizada (.env no PC3)

```env
# Chaves de API
ANTHROPIC_API_KEY=...
OPENAI_API_KEY=...
GEMINI_API_KEY=...
QWEN_API_KEY=...
GROQ_API_KEY=...

# Modelos por função
MODEL_ORCHESTRATOR=gemini-2.0-flash  # decisão central
MODEL_HEAVY=claude-sonnet            # tarefas pesadas
MODEL_CHAT=gpt-4o-mini               # conversação
MODEL_FAST=groq/llama-3.3-70b        # tarefas rápidas
MODEL_CLASSIFY=gemini-2.0-flash      # classificação
MODEL_FALLBACK=qwen2.5-72b           # fallback geral

# Limites de custo diário
MAX_DAILY_COST_USD=1.50
MAX_MONTHLY_COST_USD=12.00
DEFAULT_MAX_INPUT_TOKENS=15000
```

---

## Ferramenta de Roteamento

**LiteLLM** — proxy unificado que abstrai todos os provedores numa única API.

- Recebe a requisição
- Aplica a lógica de roteamento
- Faz fallback automático se o provedor falhar
- Registra custo e uso por provedor
- Permite trocar modelos sem alterar o código dos agentes

Roda no **PC3** como container Docker.

**LangGraph** fica acima do LiteLLM.

- Decide o fluxo
- Escolhe agente
- Decide se precisa confirmação
- Chama LiteLLM apenas quando precisa de IA

---

## Fluxo de Roteamento

```
Comando do usuário
        ↓
Orquestrador LangGraph no PC3
        ↓
Classificação da tarefa (Gemini Flash)
        ↓
Seleção de agente especializado
        ↓
LiteLLM seleciona modelo/provedor adequado
        ↓
Envia para provedor primário
        ↓ (se falhar)
Fallback automático para próximo provedor
        ↓
Retorna resposta
```

---

## Referências

- [[01-Arquitetura/Fluxo-de-Comando|Fluxo-de-Comando]] — como o comando chega até o roteamento
- [[01-Arquitetura/Arquitetura|Arquitetura]] — onde cada serviço roda
- [[04-Automacoes/N8N|N8N]] — como os workflows acionam o roteador
- [[03-IA-Agentes/Agentes|Agentes]] — quais agentes recebem as tarefas
- [[03-IA-Agentes/Monitoramento-Tokens|Monitoramento-Tokens]] — custo e observabilidade por modelo
