# N8N

Ferramenta de automação visual que conecta todos os serviços do sistema.

---

## O que é o N8N

N8N é uma plataforma de automação open source. Funciona como um "se isso, então aquilo" visual — você conecta blocos (nodes) que representam serviços, condições e ações.

Roda no **PC3** como container Docker. Acessível via browser na rede local.

---

## Conceitos Básicos

| Conceito | O que é |
|----------|---------|
| **Workflow** | Um fluxo de automação completo |
| **Node** | Um bloco dentro do workflow (ação, condição, serviço) |
| **Trigger** | O gatilho que inicia o workflow (evento, agendamento, webhook) |
| **Webhook** | URL que recebe dados externos e dispara um workflow |
| **Credenciais** | Chaves de API salvas com segurança no N8N |

---

## Como Funciona na Prática

```
Trigger (evento acontece)
        ↓
Node 1 — processa / filtra dados
        ↓
Node 2 — chama IA (Claude, Groq, etc.)
        ↓
Node 3 — executa ação (SSH, API, banco)
        ↓
Node 4 — notifica usuário
```

---

## Papel no Sistema Jarvis

O N8N é a camada de automação da arquitetura. Ele:
- Recebe comandos do usuário (via webhook ou agendamento)
- Aciona a API Jarvis ou recebe ordens dela
- Executa ações nos PCs via SSH
- Conecta todos os serviços entre si
- Automatiza tarefas recorrentes

O N8N não deve ser o cérebro principal.

O cérebro é o orquestrador LangGraph no PC3.

O N8N executa fluxos, integra serviços e lida com automações repetíveis.

---

## Workflows Prioritários

### 1. Webhook Jarvis → Workflow
Recebe ordem da API Jarvis → executa workflow específico → retorna resultado.

### 2. Alerta de Container com Falha
Monitora containers → detecta falha → tenta restart → alerta se não resolver.

### 3. Backup Automático Diário
Todo dia às 3h → SSH no PC1 → dump do PostgreSQL → salva no Nextcloud.

### 4. Alerta de Movimento (Frigate)
Frigate detecta movimento → N8N recebe webhook → envia notificação com imagem.

### 5. Relatório Semanal de Uptime
Todo domingo → coleta métricas dos PCs → IA formata relatório → envia por notificação.

### 6. Deploy Automático
Comando "faz deploy" → SSH no PC1 → git pull → docker compose restart → confirma status.

### 7. Workflow do Agente de Código
Recebe pedido do orquestrador → executa script, cria automação ou consulta repositório → devolve logs.

---

## Integrações que o N8N suporta (relevantes para o projeto)

| Integração | Uso |
|-----------|-----|
| **SSH** | Executar comandos nos PCs |
| **HTTP Request** | Chamar APIs (LiteLLM, Frigate, Nextcloud) |
| **PostgreSQL** | Ler e salvar dados no banco |
| **Webhook** | Receber eventos externos |
| **Cron** | Agendamentos |
| **Telegram / WhatsApp** | Receber comandos e enviar notificações |
| **Home Assistant** | Integrar com celular e automações de casa |
| **GitHub** | Monitorar repositórios |

---

## Roadmap de Aprendizado N8N

Para construir os workflows deste projeto, estudar nessa ordem:

1. **Interface básica** — criar primeiro workflow simples (ex: webhook → resposta)
2. **Nodes essenciais** — HTTP Request, SSH, Cron, IF (condição)
3. **Credenciais** — salvar chaves de API com segurança
4. **Webhook** — receber dados externos e processar
5. **Integração com IA** — chamar LiteLLM via HTTP Request
6. **Integração com API Jarvis** — receber ordens do orquestrador via webhook
7. **SSH no N8N** — executar comandos nos PCs remotamente
8. **Error handling** — tratar falhas e acionar fallback

---

## Instalação (PC3)

```yaml
# docker-compose.yml (trecho)
n8n:
  image: n8nio/n8n
  ports:
    - "5678:5678"
  environment:
    - N8N_BASIC_AUTH_ACTIVE=true
    - N8N_BASIC_AUTH_USER=admin
    - N8N_BASIC_AUTH_PASSWORD=${N8N_PASSWORD}
    - DB_TYPE=postgresdb
    - DB_POSTGRESDB_HOST=postgres
    - DB_POSTGRESDB_DATABASE=n8n
  volumes:
    - n8n_data:/home/node/.n8n
```

Acesso: `http://192.168.1.22:5678` na rede local, ou via Tailscale de qualquer lugar.

---

## Referências

- [[01-Arquitetura/Arquitetura|Arquitetura]] — onde o N8N roda
- [[01-Arquitetura/Fluxo-de-Comando|Fluxo-de-Comando]] — fluxo que o N8N implementa
- [[01-Arquitetura/Capacidades|Capacidades]] — workflows a construir
- [[01-Arquitetura/Roteamento-IA|Roteamento-IA]] — como N8N aciona o LiteLLM
- [[03-IA-Agentes/Agentes|Agentes]] — quais agentes podem acionar workflows
