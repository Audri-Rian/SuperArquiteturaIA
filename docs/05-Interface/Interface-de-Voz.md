# Interface de Voz

Desenho da interface estilo Jarvis no computador pessoal.

---

## Decisão Principal

A voz roda no computador pessoal.

O processamento pesado roda no servidor principal.

```
Notebook pessoal
  ↓
Detecta "Jarvis"
  ↓
Converte voz para texto
  ↓
Envia comando para API no PC3
  ↓
PC3 orquestra agentes/modelos/ferramentas
  ↓
Resposta volta para o notebook
  ↓
Notebook fala a resposta
```

---

## Componentes

| Componente | Onde roda | Função |
|------------|-----------|--------|
| Wake word | Notebook | Detectar a palavra "Jarvis" |
| STT | Notebook ou API | Converter fala em texto |
| Cliente Jarvis | Notebook | Enviar comando para o PC3 |
| API Jarvis | PC3 | Receber comando autenticado |
| Orquestrador | PC3 | Decidir agente e ação |
| TTS | Notebook | Falar a resposta final |

---

## Fluxo de Comando por Voz

1. Usuário fala: "Jarvis, verifica o status dos servidores".
2. Cliente local detecta "Jarvis".
3. Cliente grava o comando.
4. STT transforma áudio em texto.
5. Cliente envia `POST /commands` para o PC3.
6. Orquestrador classifica como infraestrutura.
7. Agente de infraestrutura coleta status via SSH/Prometheus.
8. Resposta retorna em texto curto.
9. TTS fala a resposta no notebook.

---

## Requisitos do Cliente Local

- rodar em segundo plano no Windows/WSL;
- iniciar junto com o sistema;
- ter chave de API local para chamar o PC3;
- funcionar na rede local e via Tailscale;
- ter modo texto como fallback se microfone falhar;
- não enviar áudio 24h para APIs externas.

---

## Cuidados de Custo

O wake word deve ser local.

O sistema só chama IA quando:

- a palavra "Jarvis" é detectada;
- o comando foi transcrito;
- existe intenção real para processar.

Isso evita custo contínuo.

---

## Próximo Passo

MVP recomendado:

- Python no notebook;
- wake word local;
- STT simples;
- chamada HTTP para o PC3;
- TTS local do Windows.

Depois evoluir para interface visual.
