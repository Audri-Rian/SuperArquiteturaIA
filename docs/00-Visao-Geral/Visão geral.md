# Visão Geral do Projeto

A ideia central NÃO é transformar notebooks velhos em “máquinas de mineração” ou “fazenda de processamento”.

A ideia correta é:

> transformar hardware velho em uma infraestrutura pessoal inteligente, modular e automatizada.

O valor do sistema não está no hardware.  
O valor está:

- na automação
    
- na orquestração
    
- nos agentes
    
- na persistência
    
- na integração entre serviços
    
- na IA distribuída
    
- na centralização de contexto/memória
    

---

# Objetivo Principal

Construir uma espécie de:

- Jarvis pessoal
    
- sistema operacional pessoal baseado em IA
    
- central de automação
    
- orquestrador de tarefas
    
- homelab inteligente
    
- assistente persistente
    

O sistema deve:

- funcionar 24h
    
- ser modular
    
- ser expansível
    
- consumir poucos recursos
    
- reduzir custo de tokens
    
- integrar múltiplas IAs
    
- controlar outros dispositivos
    
- executar tarefas automaticamente
    
- possuir memória/contexto
    
- integrar vigilância e monitoramento

- ter interface de voz estilo Jarvis no computador pessoal

- monitorar tokens e custos em tempo real
    

---

# Hardware Disponível

## Equipamentos

- 3 notebooks básicos
    
- 1 celular antigo
    

---

# Filosofia da Arquitetura

A arquitetura NÃO deve depender:

- exclusivamente de APIs pagas
    
- exclusivamente de cloud
    
- exclusivamente de uma IA
    

O ideal é:

# arquitetura híbrida

Misturando:

- IA local
    
- APIs premium
    
- automações
    
- processamento distribuído
    
- eventos
    
- memória persistente
    

---

# Problema Principal Identificado

## Tokens / Custos de API

Se uma IA premium:

- GPT
    
- Claude
    
- Gemini
    

ficar:

- ouvindo
    
- raciocinando
    
- processando
    

24h por dia…

o custo explode.

---

# Solução Encontrada

## Arquitetura híbrida

### IA local

Responsável por:

- memória
    
- automações
    
- classificação
    
- contexto
    
- comandos simples
    
- interpretação leve
    
- OCR
    
- embeddings
    
- monitoramento

Na decisão atual, IA local pesada não é prioridade porque o hardware é fraco.

O componente local mais importante será o **cliente de voz**, não um LLM local.
    

### APIs premium

Responsáveis apenas por:

- raciocínio pesado
    
- análise profunda
    
- código complexo
    
- tarefas avançadas

O orquestrador roda no servidor principal, mas chama APIs externas.

Ele deve usar modelo barato para decisão comum e modelos fortes apenas quando a tarefa justificar.
    

---

# Conceito Principal

Você NÃO quer:

# “uma IA”

Você quer:

# “um ecossistema de IAs”

---

# Arquitetura Multi-LLM

O sistema deve possuir:

- múltiplos provedores
    
- múltiplas APIs
    
- múltiplos modelos
    
- fallback automático
    
- roteamento inteligente

Ferramentas base:

- **LangGraph** para orquestração modular

- **LiteLLM** para trocar provedores/modelos

- **LangSmith** para traces, tokens, custos e desempenho

- **n8n** para automações e integrações
    

---

# Ideia do .env Centralizado

Exemplo conceitual:

OPENAI_API_KEY=...  
CLAUDE_API_KEY=...  
GEMINI_API_KEY=...

DEFAULT_MODEL=gpt-4.1-mini  
CHEAP_MODEL=gemini-flash  
CODING_MODEL=claude-sonnet  
LOCAL_MODEL=llama3

MAX_DAILY_COST=10

Versão atualizada para o MVP:

MODEL_ORCHESTRATOR=gemini-flash  
MODEL_CODE=claude-sonnet  
MODEL_RESEARCH=gemini-pro  
MODEL_FAST=gemini-flash  

MAX_DAILY_COST_USD=1.50  
MAX_MONTHLY_COST_USD=12.00  
DEFAULT_MAX_INPUT_TOKENS=15000

---

# Conceito do Router

O sistema deve decidir automaticamente:

- qual IA usar
    
- baseado em:
    
    - custo
        
    - velocidade
        
    - contexto
        
    - especialidade
        
    - disponibilidade

    - assertividade

    - risco da ação

    - agente responsável
        

---

# Exemplo de Separação de Responsabilidades

## Claude

- programação pesada
    
- análise profunda
    
- arquitetura
    
- refatoração
    

## GPT

- multimodal
    
- conversação
    
- visão geral
    
- raciocínio híbrido
    

## Gemini

- tarefas baratas
    
- respostas rápidas
    
- classificações simples
    

## IA local

- memória
    
- automações
    
- vigilância
    
- embeddings
    
- eventos
    
- interpretação simples

Observação atual: essa parte fica como possibilidade futura. No MVP, a prioridade é API externa + controle de custo, porque os PCs têm pouca RAM.
    

---

# Conceito de Fallback

Se:

- Claude cair  
    → usa GPT
    

Se:

- GPT estiver caro  
    → usa Gemini
    

Se:

- internet cair  
    → executa apenas automações locais sem LLM pesado
    

---

# Conceito de Agentes Especializados

Cada agente possui:

- uma função
    
- um modelo ideal
    
- ferramentas específicas
    

---

## Exemplos

### Agente Programador

Modelo:

- Claude
    

Funções:

- código
    
- debugging
    
- análise de projeto
    

---

### Agente Conversacional

Modelo:

- GPT
    

Funções:

- interação natural
    
- respostas multimodais
    

---

### Agente Econômico

Modelo:

- Gemini Flash
    

Funções:

- tarefas simples
    
- resumos
    
- classificações
    

---

### Agente de Memória / Automação Local

Modelo:

- modelo barato via API no MVP; Ollama/llama.cpp apenas como pesquisa futura
    

Funções:

- automação
    
- memória
    
- persistência
    
- eventos
    

---

# Estrutura Física dos Computadores

---

# PC3 — Cérebro Central

Função:

- servidor principal
    
- orquestração
    
- memória
    
- automação
    
- APIs
    
- controle central
    

Sistema:

- Ubuntu Server
    

Ferramentas:

- Docker
    
- n8n
    
- PostgreSQL
    
- Tailscale

- LangGraph

- LiteLLM

- LangSmith
    

Responsabilidades:

- roteamento de IA
    
- workflows
    
- agentes
    
- SSH
    
- filas
    
- APIs
    
- integração geral
    

---

# PC1 — Telemedicina / Worker controlado

Função:

- processamento sob demanda
    

Responsabilidades:

- compilação
    
- tarefas pesadas
    
- processamento remoto
    

Fluxo:

- acordado via Wake-on-LAN
    
- executa tarefa
    
- desliga automaticamente
    

---

# PC2 — Vigilância / Storage

Função:

- NAS
    
- gravações
    
- backups
    
- logs
    
- monitoramento
    

Ferramentas:

- Frigate
    
- MotionEye
    
- Nextcloud
    

Responsabilidades:

- armazenar imagens
    
- vigilância
    
- backups
    
- arquivos
    

---

# Papel do Celular

O celular NÃO é descartável.

Ele pode funcionar como:

- interface principal
    
- microfone do Jarvis
    
- câmera móvel
    
- sensor
    
- gateway
    
- terminal SSH
    
- GPS
    
- autenticação
    
- push notifications
    

---

# Aplicativos Importantes no Celular

- Termux
    
- Tailscale
    
- Home Assistant
    

---

# Conceito Central do Sistema

O sistema deve ser:

# orientado a eventos

---

# Fluxo Conceitual

Evento acontece  
↓  
Sistema detecta  
↓  
IA interpreta  
↓  
Automação decide  
↓  
Executa ação

---

# Exemplo Real de Fluxo

Você fala:  
“Quando meu computador principal ligar, execute atualização do projeto.”

Fluxo:

Notebook capta "Jarvis" e transcreve comando  
↓  
Servidor central recebe  
↓  
Orquestrador LangGraph interpreta intenção  
↓  
n8n cria workflow  
↓  
Servidor detecta computador online  
↓  
SSH conecta  
↓  
Executa script  
↓  
Retorna resultado

---

# Conceito Importante

A IA NÃO deve:

- “pensar 24h”
    

A IA deve:

- ser acionada por eventos
    

---

# Fluxo Correto

Eventos:

- movimento detectado
    
- computador online
    
- mensagem recebida
    
- tarefa agendada
    
- câmera ativada
    
- comando de voz
    

↓

IA interpreta apenas quando necessário.

---

# Sistema de Vigilância

Objetivo:

- integrar câmeras
    
- detectar movimento
    
- gerar eventos
    
- criar automações
    

Possibilidades:

- detectar pessoas
    
- reconhecer padrões
    
- enviar alertas
    
- iniciar gravações
    
- automatizar respostas
    

---

# Estrutura de Rede

O sistema deve permitir:

- SSH remoto
    
- Wake-on-LAN
    
- VPN privada
    
- acesso remoto seguro
    

Ferramentas:

- Tailscale
    
- WireGuard
    

---

# Conceito de Gateway Central

Toda a infraestrutura conversa com:

# um único gateway

Arquitetura:

Notebook/Celular  
↓  
API Jarvis no PC3  
↓  
Orquestrador LangGraph  
├── Claude  
├── GPT  
├── Gemini  
├── LiteLLM  
├── n8n  
└── Workers

---

# Decisões Atuais

- Orquestrador roda no PC3, usando APIs externas.

- LangGraph organiza o fluxo de decisão.

- LiteLLM centraliza múltiplas APIs.

- Gemini Flash é candidato principal para orquestração barata.

- Claude Sonnet/Gemini Pro entram nos agentes que precisam de mais qualidade.

- n8n executa automações, mas não substitui o orquestrador.

- Notebook pessoal fica como interface de voz, controle e monitoramento.

- Wake word "Jarvis" deve ser local para evitar custo contínuo.

- Monitoramento de tokens/custos é obrigatório desde o MVP.

---

# Próximos Documentos

- [[03-IA-Agentes/Agentes|Agentes]]
- [[03-IA-Agentes/Monitoramento-Tokens|Monitoramento-Tokens]]
- [[05-Interface/Interface-de-Voz|Interface-de-Voz]]
- [[06-Implementacao/Estrutura-de-Codigo|Estrutura-de-Codigo]]

---

# Objetivo Final

Criar:

- um sistema operacional pessoal
    
- modular
    
- persistente
    
- automatizado
    
- distribuído
    
- inteligente
    
- expansível
    

capaz de:

- executar tarefas
    
- controlar dispositivos
    
- automatizar processos
    
- integrar múltiplas IAs
    
- reduzir custos de tokens
    
- manter memória/contexto
    
- funcionar 24h
    
- servir como laboratório de IA/automações
    

---

# Conceitos-Chave para Pesquisa Posterior

## Infraestrutura

- Docker
    
- Ubuntu Server
    
- Proxmox
    
- Tailscale
    
- Wake-on-LAN
    

## Automação

- n8n
    
- Home Assistant
    

## IA Local / Futuro

- Ollama, apenas se houver hardware melhor
    
- llama.cpp, apenas para testes leves
    
- embeddings
    
- vector database
    

## Multi-LLM

- LiteLLM
    
- OpenRouter
    
- LangChain
    

## Vigilância

- Frigate
    
- MotionEye
    

## Memória

- PostgreSQL
    
- Vector DB
    
- Redis
    

## Comunicação

- APIs
    
- Webhooks
    
- SSH
    
- MQTT
    

---

# Visão Estratégica Final

A direção correta NÃO é:  
“ganhar dinheiro com hardware velho”.

A direção correta é:

# usar hardware velho para criar uma infraestrutura inteligente capaz de automatizar, integrar e escalar serviços baseados em IA.
