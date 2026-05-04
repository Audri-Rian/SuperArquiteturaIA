# Capacidades

O que o sistema consegue fazer. Foco em capacidades futuras construídas sobre a arquitetura atual.

---

## 1. Automações por Evento

Eventos do sistema disparam ações automáticas sem intervenção manual.

| Evento | Ação automática |
|--------|----------------|
| Movimento detectado (Frigate) | Notificação push + inicia gravação |
| PC offline | Alerta imediato no celular |
| Container com falha | Tenta restart automático + alerta |
| Novo arquivo no Nextcloud | IA processa e categoriza |
| Uso de RAM > 90% | Alerta + relatório de processos |
| Backup falhou | Notificação + nova tentativa agendada |

---

## 2. Integrações Externas

O sistema se conecta com serviços externos via N8N.

| Serviço | Capacidade |
|---------|-----------|
| **GitHub** | PR aberto → IA faz code review automático |
| **Email** | Recebe email → IA classifica e executa ação |
| **WhatsApp / Telegram** | Envia comando → sistema executa |
| **Google Calendar** | Evento no calendário → dispara tarefa |
| **RSS / Notícias** | Monitora feeds → resume e notifica |
| **Webhooks** | Qualquer serviço externo pode disparar ações |

---

## 3. Pipelines de IA

Fluxos completos onde a IA processa, decide e executa.

| Pipeline | Fluxo |
|----------|-------|
| **Comando de voz** | Voz → texto → spec → execução → resposta |
| **Análise de documento** | Arquivo enviado → IA resume → salva no PostgreSQL |
| **Diagnóstico de erro** | Log de erro → IA analisa → sugere ou aplica correção |
| **Code review** | Código enviado → IA revisa → retorna feedback |
| **Geração de relatório** | Comando → IA coleta dados → gera relatório formatado |
| **Agente de código** | Pedido → gera script/workflow → valida risco → executa ou pede confirmação |

---

## 4. Agendamentos

Tarefas recorrentes executadas automaticamente.

| Tarefa | Frequência |
|--------|-----------|
| Backup do banco de dados (PC1) | Diário |
| Relatório de uptime de todos os PCs | Semanal |
| Limpeza de logs antigos | Semanal |
| Verificação de saúde dos containers | A cada 5 minutos |
| Sincronização de arquivos Nextcloud | Configurável |

---

## 5. Controle de Infraestrutura

Gerenciar os PCs e serviços via comando ou automaticamente.

| Capacidade | Como |
|-----------|------|
| Reiniciar qualquer serviço | Comando → SSH → docker compose restart |
| Ver status de todos os PCs | Comando → coleta métricas → retorna resumo |
| Pausar serviço por horário | N8N agenda → para container fora do horário de uso |
| Deploy de atualização | Comando → SSH → git pull + restart |
| Executar script em qualquer PC | Comando → SSH → executa → retorna saída |

---

## 6. Vigilância Inteligente

Câmeras integradas com IA e automações.

| Capacidade | Como |
|-----------|------|
| Detecção de pessoas | Frigate + modelo de visão |
| Alerta de movimento com foto | Frigate → N8N → notificação com imagem |
| Gravação por evento | Movimento detectado → inicia gravação |
| Consulta de gravações | Comando → busca no Nextcloud → retorna vídeo |

---

## 7. Storage e Arquivos Pessoais

Gerenciar arquivos via comando.

| Capacidade | Como |
|-----------|------|
| Salvar arquivo no Nextcloud | Comando → upload via API |
| Buscar arquivo | Comando → IA busca → retorna link |
| Backup automático de pastas | N8N agenda → sincroniza com Nextcloud |

---

## N8N como Multiplicador

O N8N conecta todos esses blocos. Cada capacidade acima é um workflow no N8N:
- Recebe gatilho (evento, agendamento, comando, webhook)
- Processa com IA se necessário
- Executa ação no PC correto
- Notifica o usuário

Quanto mais workflows construídos, mais o sistema aprende a fazer sozinho.

---

## Monitoramento de Custo e Tokens

| Capacidade | Como |
|-----------|------|
| Ver custo do dia | LiteLLM/LangSmith → PostgreSQL → Grafana |
| Ver custo por agente | Orquestrador registra `agent`, `model`, `tokens` e `cost_usd` |
| Alerta de limite | Ao atingir 80% do limite diário/mensal, envia notificação |
| Bloqueio de gasto | Ao atingir 100%, bloqueia tarefas não essenciais |
| Comparar modelos | Dashboard por latência, custo, erro e sucesso |

---

## Interface Jarvis por Voz

| Capacidade | Como |
|-----------|------|
| Acordar por "Jarvis" | Wake word local no notebook |
| Comando falado | STT → API Jarvis no PC3 |
| Resposta falada | Resultado do orquestrador → TTS no notebook |
| Fallback por texto | Se microfone/STT falhar, usa chat/terminal |

---

## Referências

- [[01-Arquitetura/Arquitetura|Arquitetura]] — onde cada serviço roda
- [[01-Arquitetura/Fluxo-de-Comando|Fluxo-de-Comando]] — como comandos viram execuções
- [[01-Arquitetura/Roteamento-IA|Roteamento-IA]] — qual IA executa cada tarefa
- [[04-Automacoes/N8N|N8N]] — detalhes dos workflows
- [[03-IA-Agentes/Agentes|Agentes]] — especialização por tipo de tarefa
- [[03-IA-Agentes/Monitoramento-Tokens|Monitoramento-Tokens]] — controle de custo em tempo real
- [[05-Interface/Interface-de-Voz|Interface-de-Voz]] — voz estilo Jarvis
