# Hardware

Inventário físico das máquinas disponíveis para a SuperArquitetura.

---

## PC1

| Spec | Valor |
|------|-------|
| **CPU** | Intel Celeron 4ª geração |
| **RAM** | 4 GB |
| **Disco** | 500 GB |
| **Status** | Zerado, aguardando configuração |

---

## PC2

| Spec | Valor |
|------|-------|
| **CPU** | Intel Celeron 4ª geração (DDR3) |
| **RAM** | 4 GB |
| **Disco** | 500 GB |
| **Status** | Zerado, aguardando configuração |

> PC2 é o mais fraco dos três. Specs completos a confirmar.

---

## PC3

| Spec | Valor |
|------|-------|
| **CPU** | Intel Core i3-6006U (2 cores / 4 threads) |
| **RAM** | 4 GB |
| **Disco** | 500 GB |
| **Status** | Zerado, aguardando configuração |

> PC3 é o mais forte. Candidato natural ao papel central.

---

## Celular (antigo)

| Spec | Valor |
|------|-------|
| **CPU** | A confirmar |
| **RAM** | A confirmar |
| **Armazenamento** | A confirmar |
| **Status** | Disponível, specs desconhecidos |

> Papel a definir. Possibilidades: câmera móvel, sensor, interface de voz, gateway, terminal SSH.

---

## Notebook (controle)

Máquina pessoal do Audri. Não faz parte dos 3 servidores.
Usado para: SSH, deploy, monitoramento, Claude Code CLI e cliente de voz do Jarvis.
Roda WSL2 (Ubuntu) no Windows.

---

## Observações

- Todos com 4 GB RAM — IA local inviável (Ollama exige no mínimo 8 GB livres para modelos úteis)
- Orquestrador deve rodar no PC3 usando APIs externas; o notebook fica como interface, controle e desenvolvimento
- Papéis ainda não atribuídos — definir na próxima etapa
