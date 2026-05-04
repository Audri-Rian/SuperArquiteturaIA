# Memoria do Sistema

Desenho de memoria para o projeto SuperArquiteturaIA.

---

## Objetivo

Separar memoria em camadas para evitar confusao entre historico, contexto operacional e conhecimento recuperavel.

O sistema deve ter tres tipos principais de memoria:

| Camada | Onde fica | Funcao |
|--------|-----------|--------|
| **Memoria historica** | `MEMORY_PALACE.md` | Registrar fatos e decisoes imutaveis em ordem cronologica |
| **Memoria operacional** | PostgreSQL | Guardar comandos, execucoes, custos, traces resumidos e status |
| **Memoria semantica futura** | Vector DB / embeddings | Recuperar trechos relevantes por significado |

---

## MEMORY_PALACE.md

O `MEMORY_PALACE.md` e o diario tecnico imutavel do projeto.

Ele deve ser usado para:

- decisoes arquiteturais;
- mudancas importantes de estrategia;
- problemas e solucoes aplicadas;
- falhas relevantes;
- custos e limites definidos;
- escolhas de modelos, agentes e ferramentas;
- eventos que mudam o rumo do projeto.

Ele nao deve ser usado para:

- logs brutos;
- saidas completas de comandos;
- dados sensiveis;
- chaves de API;
- registros repetitivos de monitoramento;
- metricas de alta frequencia.

---

## Como os Agentes Devem Usar

Antes de tarefas importantes, o orquestrador deve consultar:

1. [[07-Memoria/MEMORY_PALACE|MEMORY_PALACE]]
2. documento especifico da area, por exemplo [[03-IA-Agentes/Agentes|Agentes]]
3. historico operacional no PostgreSQL, se existir

Depois de uma tarefa importante, o agente deve propor um novo registro.

O registro pode ser acrescentado automaticamente apenas se:

- nao contiver segredo;
- documentar fato ou decisao real;
- estiver no formato padrao;
- for acrescentado ao final;
- nao alterar registros antigos.

Para eventos de alto impacto, o agente deve pedir confirmacao antes de registrar.

---

## Politica de Escrita

Fluxo recomendado:

```text
Evento relevante
  ↓
Agente cria resumo estruturado
  ↓
Orquestrador valida formato e risco
  ↓
Registro e anexado ao final do MEMORY_PALACE.md
  ↓
PostgreSQL salva metadados: data, agente, arquivo, hash e tags
```

---

## Tags Recomendadas

Tags podem ser adicionadas dentro de `Referencias` ou no texto do contexto.

Exemplos:

- `#arquitetura`
- `#agentes`
- `#n8n`
- `#voz`
- `#custos`
- `#infraestrutura`
- `#decisao`
- `#problema`
- `#correcao`

---

## Regras Para Evitar Memoria Ruim

- Nao registrar pensamento temporario como decisao.
- Marcar hipoteses explicitamente.
- Nao apagar erro antigo depois que ele foi corrigido.
- Nao registrar segredo.
- Nao registrar log bruto grande.
- Nao compactar historico antigo.
- Preferir registros curtos e densos.

---

## Integracao Futura com Codigo

No MVP, basta manter `MEMORY_PALACE.md` no vault.

Na implementacao do servidor, criar um servico:

```text
server/app/memory/
  memory_palace.py
  schemas.py
  append_only_store.py
```

Responsabilidades:

- validar template;
- acrescentar registro ao final;
- impedir edicao destrutiva;
- gerar hash do conteudo;
- salvar metadados no PostgreSQL;
- permitir busca por data, tag e texto.
