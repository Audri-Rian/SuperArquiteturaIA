from app.config import Settings, get_settings


class LiteLLMClient:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    async def complete(self, model: str, messages: list[dict[str, str]]) -> str:
        raise NotImplementedError("Conectar ao LiteLLM proxy no proximo passo.")
