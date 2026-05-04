# Fluxo de Comando

Como um comando do usuário vira uma tarefa executada no sistema.

---

## Visão Geral

```
Usuário (voz ou texto)
        ↓
Entrada (Notebook / Celular)
        ↓
Cliente local detecta "Jarvis" se for voz
        ↓
Comando chega na API Jarvis no PC3
        ↓
Orquestrador LangGraph analisa intenção, risco e agente
        ↓
Geração de Spec (requirements → design → tasks)
        ↓
Validação / ajuste com usuário (se necessário)
        ↓
Roteamento para agente, modelo, PC e ferramenta correta
        ↓
Execução
        ↓
Resultado + notificação ao usuário
```

---

## Etapas Detalhadas

### 1. Entrada do Comando

O usuário envia um comando por:
- **Voz no notebook** — wake word "Jarvis", STT, envio para API no PC3 e resposta via TTS
- **Voz no celular** — alternativa futura via Home Assistant ou Termux
- **Texto** — terminal SSH, chat, ou interface web

Exemplos:
- "Reinicia o servidor de telemedicina"
- "Me manda um relatório de uptime dos últimos 7 dias"
- "Cria um backup do banco de dados agora"

---

### 2. Entrada na API Jarvis

O cliente local envia o comando para o servidor principal:

```http
POST /commands
Authorization: Bearer <JARVIS_API_KEY>
```

Payload conceitual:

```json
{
  "source": "notebook_voice",
  "text": "verifica o status dos servidores",
  "mode": "voice"
}
```

---

### 3. Análise do Comando (Orquestrador)

O orquestrador LangGraph recebe o comando e:
- Identifica a **intenção** (o que o usuário quer)
- Identifica o **escopo** (qual PC, qual serviço)
- Identifica **ambiguidades** (o que está faltando para executar)
- Define **risco** (baixo, médio, alto)
- Seleciona **agente especializado**
- Seleciona **modelo/API** via LiteLLM
- Registra trace no LangSmith e custo no logger local

---

### 4. Geração de Spec

Inspirado no modelo Kiro (requirements → design → tasks).

#### Requirements
O que precisa acontecer para o comando ser considerado concluído.

#### Design
Como vai ser executado — qual PC, qual ferramenta, qual sequência de ações.

#### Tasks
Lista de ações atômicas e ordenadas para executar.

Exemplo para "reinicia o servidor de telemedicina":
```
Requirements:
- Serviço nginx + laravel no PC1 deve estar rodando após a execução

Design:
- SSH no PC1
- docker compose restart nos containers da telemedicina

Tasks:
1. SSH → PC1
2. cd ~/telemedicina-pc1
3. docker compose restart
4. Verificar status dos containers
5. Retornar resultado ao usuário
```

---

### 5. Validação (opcional)

Para comandos destrutivos ou ambíguos, o sistema pergunta ao usuário antes de executar.

Exemplos que exigem confirmação:
- Deletar arquivos
- Derrubar serviços em produção
- Ações irreversíveis

---

### 6. Roteamento

O sistema decide:
- **Qual PC** executa a tarefa
- **Qual IA** interpreta e gera o spec
- **Qual agente** assume a tarefa
- **Qual ferramenta** é acionada (SSH, n8n workflow, script)
- **Qual limite de custo/tokens** vale para a execução

Ver [[01-Arquitetura/Roteamento-IA|Roteamento-IA]] para detalhes.

---

### 7. Execução

PC3 (Jarvis) executa a ação por:

- n8n workflow;
- SSH no PC alvo;
- API interna/externa;
- script versionado;
- consulta ao PostgreSQL/Prometheus.

---

### 8. Resultado

- Saída do comando retorna ao usuário
- Resultado salvo no PostgreSQL (histórico)
- Tokens/custo salvos no monitoramento
- Trace salvo no LangSmith
- Notificação push no celular via Home Assistant
- Resposta falada no notebook quando a entrada veio por voz

---

## Tipos de Comando

| Tipo | Exemplo | Confirmação necessária |
|------|---------|----------------------|
| **Consulta** | "Status dos serviços" | Não |
| **Ação simples** | "Reinicia nginx" | Não |
| **Ação destrutiva** | "Deleta os logs antigos" | Sim |
| **Tarefa complexa** | "Configura novo serviço X" | Sim — valida spec antes |
| **Automação** | "Todo dia às 3h faz backup" | Sim — cria workflow n8n |

---

## Referências

- [[01-Arquitetura/Arquitetura|Arquitetura]] — mapa de dispositivos e serviços
- [[01-Arquitetura/Roteamento-IA|Roteamento-IA]] — qual IA executa cada tipo de tarefa
- [[04-Automacoes/N8N|N8N]] — como workflows automatizam o fluxo
- [[05-Interface/Interface-de-Voz|Interface-de-Voz]] — como o comando falado entra no sistema
- [[03-IA-Agentes/Agentes|Agentes]] — como o orquestrador distribui tarefas
