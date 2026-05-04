from app.config import Settings


def build_model_registry(settings: Settings) -> dict[str, list[str]]:
    return {
        "orchestrator": [settings.model_orchestrator, settings.model_research, settings.model_code],
        "heavy": [settings.model_code, settings.model_research, settings.model_fallback],
        "fast": [settings.model_fast, settings.model_fallback],
        "research": [settings.model_research, settings.model_fallback],
    }
