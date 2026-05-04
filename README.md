# SuperArquiteturaIA

Implementacao inicial do ecossistema Jarvis pessoal descrito no vault Obsidian.

## Estrutura

- `server/`: API Jarvis, orquestrador, agentes, providers, ferramentas, memoria e observabilidade.
- `client/voice/`: cliente local de voz/texto para chamar a API.
- `workflows/n8n/`: exports versionados dos workflows n8n.
- `scripts/`: automacoes de manutencao e deploy.
- `docs/`: documentacao tecnica do repositorio.

## MVP

1. API `POST /commands`.
2. Orquestrador simples por intencao.
3. Agentes especializados desacoplados de provedor.
4. Cliente local em modo texto.
5. Logging inicial de custo/tokens.

## Desenvolvimento

```bash
cd server
cp .env.example .env
uvicorn app.main:app --reload
```

Em outro terminal:

```bash
cd client/voice
cp .env.example .env
python jarvis_client.py "verifica o status dos servidores"
```
