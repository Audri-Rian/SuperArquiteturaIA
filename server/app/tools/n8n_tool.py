class N8NTool:
    async def trigger_webhook(self, name: str, payload: dict) -> dict:
        raise NotImplementedError("Implementar chamada HTTP para webhooks n8n.")
