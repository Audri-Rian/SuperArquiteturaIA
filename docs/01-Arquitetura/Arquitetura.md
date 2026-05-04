# Arquitetura

Visão geral da distribuição de papéis e serviços entre os dispositivos.

---

## Mapa de Dispositivos

| Dispositivo | Papel | Serviços |
|-------------|-------|---------|
| **PC3** (i3-6006U) | Servidor principal / Orquestrador Jarvis | LangGraph, LiteLLM, n8n, Redis, PostgreSQL, Mosquitto, Tailscale |
| **PC1** (Celeron 4ª gen) | Telemedicina | Nginx, Laravel, PostgreSQL, Redis, RabbitMQ, MinIO, Cloudflare Tunnel |
| **PC2** (Celeron 4ª gen) | Vigilância / Storage pessoal | Frigate, Nextcloud, Uptime Kuma |
| **Notebook** (pessoal) | Interface Jarvis + Controle + Monitoramento | Wake word, STT/TTS, cliente de voz, Claude Code, Prometheus, Grafana, SSH |
| **Celular** (antigo) | Interface móvel + Monitoramento | Termux, Tailscale, Home Assistant, Grafana Mobile |

---

## Diagrama

```
                        [ Notebook — Controle ]
                        Claude Code + SSH + Grafana
                                │
                    ┌───────────┼───────────┐
                    ▼           ▼           ▼
              [ PC3 ]        [ PC1 ]      [ PC2 ]
              Servidor       Telemedicina Vigilância
              LangGraph      Laravel      Frigate
              LiteLLM        MinIO        Nextcloud
              n8n            PostgreSQL   Uptime Kuma
              PostgreSQL     Redis
              Redis          RabbitMQ
              Mosquitto
              Tailscale     Cloudflare
                    │           │
                    └─────┬─────┘
                          │
                    [ Celular ]
                    Interface móvel
                    Voz + Notificações
                    Monitoramento
```

---

## Princípios da Arquitetura

- **Orquestrador no servidor principal** — PC3 executa a lógica central, mas usa APIs externas para IA; não roda modelo local pesado.
- **IA não roda localmente nos notebooks fracos** — hardware insuficiente (4 GB RAM cada). O processamento inteligente fica nas APIs e o PC3 coordena chamadas, contexto e execução.
- **Agentes especializados** — o sistema é dividido em agente de código, pesquisa, automação, infraestrutura, voz e memória.
- **Qualidade antes de velocidade extrema** — o orquestrador deve priorizar assertividade e roteamento correto; modelos rápidos/baratos entram onde o risco é baixo.
- **Orientado a eventos** — IA é acionada por eventos, não fica processando 24h.
- **Controle centralizado** — PC3 orquestra os outros via SSH, APIs internas e automações n8n.
- **Múltiplas APIs** — o sistema deve permitir troca de provedor/modelo sem reescrever os agentes.
- **Acesso remoto** — Tailscale garante VPN privada entre todos os dispositivos.
- **Monitoramento externo** — Prometheus + Grafana no notebook, independente dos servidores.
- **Monitoramento de tokens** — LangSmith/LiteLLM registram uso, custo, latência e falhas por agente/modelo.

---

## Fluxo de Comando (Jarvis)

```
Você (voz/texto no celular ou notebook)
        ↓
Cliente local detecta "Jarvis" e converte voz em texto
        ↓
Comando chega ao PC3 por API/webhook
        ↓
Orquestrador LangGraph decide agente, ferramenta e modelo
        ↓
LiteLLM roteia para Gemini Flash, Claude, Gemini Pro, GPT etc.
        ↓
Agente executa via n8n, SSH, API ou script
        ↓
Resultado retorna + salvo no PostgreSQL
        ↓
Resposta por voz no notebook/celular + notificação
```

---

## Componentes Lógicos

| Componente | Onde roda | Função |
|------------|-----------|--------|
| **Cliente de voz** | Notebook pessoal | Detecta "Jarvis", grava áudio, faz STT/TTS e chama o servidor |
| **API Gateway Jarvis** | PC3 | Recebe comandos do notebook/celular e autentica requisições |
| **Orquestrador LangGraph** | PC3 | Decide plano, agente, ferramenta, modelo e necessidade de confirmação |
| **Agentes** | PC3/API externa | Executam especialidades: código, pesquisa, automação, infraestrutura, memória |
| **LiteLLM** | PC3 | Centraliza múltiplos provedores e fallback entre modelos |
| **n8n** | PC3 | Executa automações visuais, webhooks, cron, integrações e tarefas recorrentes |
| **PostgreSQL** | PC3 | Histórico, memória operacional, logs, custos e execuções |
| **MEMORY_PALACE.md** | Vault Obsidian | Memória histórica imutável de fatos e decisões |
| **LangSmith** | Cloud/API | Observabilidade de traces, tokens, custo e qualidade das chamadas |

---

## Referências

- [[02-Infraestrutura/Hardware|Hardware]] — specs e status de cada dispositivo
- [[00-Visao-Geral/Visão geral|Visão geral]] — contexto e filosofia do projeto
- [[03-IA-Agentes/Agentes|Agentes]] — papéis dos agentes especializados
- [[03-IA-Agentes/Monitoramento-Tokens|Monitoramento-Tokens]] — controle de custos, tokens e traces
- [[05-Interface/Interface-de-Voz|Interface-de-Voz]] — desenho do Jarvis por voz no PC pessoal
- [[07-Memoria/MEMORY_PALACE|MEMORY_PALACE]] — memória histórica imutável do projeto
