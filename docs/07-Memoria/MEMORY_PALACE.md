# MEMORY_PALACE

Memoria cronologica imutavel do projeto SuperArquiteturaIA.

Este arquivo registra fatos, decisoes, impactos, dificuldades, solucoes e proximos passos. Ele deve ser legivel por pessoas e por agentes de IA.

---

## Regras

- Este arquivo e aditivo e imutavel em relacao ao historico.
- Nenhum evento anterior deve ser alterado, removido, reescrito ou compactado.
- Novos registros devem sempre ser acrescentados ao final do arquivo.
- Cada registro deve informar data, horario, contexto, decisao, impacto, dificuldades, solucao aplicada, referencias e proximos passos.
- Quando um registro depender de um evento anterior, a referencia deve apontar para a data e horario do evento relacionado.
- O texto deve ser objetivo, tecnico e legivel por agentes e pessoas.
- O formato deve favorecer futura quebra em chunks, com secoes curtas e previsiveis.
- Problemas, tentativas malsucedidas, desvios de estrategia e correcoes aplicadas devem ser preservados.
- Este arquivo documenta fatos e decisoes.
- Hipoteses devem ser marcadas explicitamente como hipoteses.
- Correcoes de registros anteriores devem ser feitas por novo registro, nunca editando o registro antigo.

---

## Template de Registro

```text
YYYY-MM-DD HH:MM TZ

Contexto:

Decisao:

Impacto:

Dificuldades:

Solucao aplicada:

Referencias:

Proximos passos:
```

---

## Registros

### 2026-05-03 00:00 America/Sao_Paulo

Contexto: Projeto SuperArquiteturaIA esta sendo organizado como um sistema pessoal de multiplas IAs, com orquestrador central, agentes especializados, automacoes via n8n, interface de voz estilo Jarvis e monitoramento de tokens/custos.

Decisao: Adotar um arquivo MEMORY_PALACE.md como memoria cronologica imutavel para registrar fatos e decisoes relevantes do projeto.

Impacto: O projeto passa a ter uma fonte historica consultavel por humanos e agentes, reduzindo perda de contexto entre sessoes e evitando reescrita acidental de decisoes antigas.

Dificuldades: Conversas longas com IAs podem perder contexto, compactar informacoes importantes ou misturar hipoteses com decisoes definitivas.

Solucao aplicada: Criacao deste arquivo em 07-Memoria/MEMORY_PALACE.md com regras de escrita, template previsivel e primeiro registro de inicializacao.

Referencias: [[00-Visao-Geral/Visão geral|Visão geral]]; [[01-Arquitetura/Arquitetura|Arquitetura]]; [[03-IA-Agentes/Agentes|Agentes]]; [[03-IA-Agentes/Monitoramento-Tokens|Monitoramento-Tokens]].

Proximos passos: Definir como o orquestrador e os agentes devem consultar e acrescentar registros neste arquivo sem alterar historico existente.

### 2026-05-03 15:13 America/Sao_Paulo

Contexto: Validacao do primeiro registro do MEMORY_PALACE.md apos criacao do arquivo.

Decisao: Preservar o primeiro registro como foi escrito e registrar esta observacao corretiva ao final, seguindo a regra append-only.

Impacto: O historico passa a demonstrar a politica correta de correcao: registros anteriores nao sao editados; ajustes sao documentados em novo evento.

Dificuldades: O primeiro registro foi criado com horario `00:00 America/Sao_Paulo`, usado como placeholder de inicializacao, nao como horario exato da escrita.

Solucao aplicada: Acrescentado novo registro informando o horario real de validacao e a decisao de manter o historico imutavel.

Referencias: Evento relacionado `2026-05-03 00:00 America/Sao_Paulo`; [[07-Memoria/Memoria-do-Sistema|Memoria-do-Sistema]].

Proximos passos: Em novos registros, usar sempre horario real obtido do sistema ou informado explicitamente pelo usuario.
