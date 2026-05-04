from app.config import Settings, get_settings
from app.schemas.commands import CommandRequest, Intent, RiskLevel, RoutingDecision


INTENT_KEYWORDS: dict[Intent, tuple[str, ...]] = {
    Intent.infra: ("servidor", "container", "docker", "rede", "ssh", "status", "backup"),
    Intent.code: ("codigo", "código", "script", "repo", "git", "bug", "teste", "deploy"),
    Intent.automation: ("workflow", "n8n", "webhook", "cron", "automatiza", "automacao", "automação"),
    Intent.research: ("pesquisa", "busca", "noticia", "resuma", "comparar", "investiga"),
    Intent.memory: ("lembra", "memoria", "memória", "salva", "registre", "preferencia"),
    Intent.voice: ("fale", "voz", "microfone", "audio", "áudio"),
}

AGENTS_BY_INTENT: dict[Intent, tuple[str, list[str]]] = {
    Intent.automation: ("automation_agent", ["n8n", "http", "postgres"]),
    Intent.code: ("code_agent", ["git", "ssh", "filesystem", "n8n"]),
    Intent.infra: ("infra_agent", ["ssh", "docker", "prometheus"]),
    Intent.research: ("research_agent", ["web", "rss"]),
    Intent.voice: ("voice_agent", ["stt", "tts"]),
    Intent.memory: ("memory_agent", ["postgres", "filesystem"]),
}


def classify_intent(command: str) -> Intent:
    normalized = command.lower()
    for intent, keywords in INTENT_KEYWORDS.items():
        if any(keyword in normalized for keyword in keywords):
            return intent
    return Intent.automation


def classify_risk(command: str) -> RiskLevel:
    normalized = command.lower()
    high_risk_words = ("apaga", "delete", "remove", "rm ", "derruba", "reset", "format")
    medium_risk_words = ("deploy", "reinicia", "restart", "altera", "muda", "executa")

    if any(word in normalized for word in high_risk_words):
        return RiskLevel.high
    if any(word in normalized for word in medium_risk_words):
        return RiskLevel.medium
    return RiskLevel.low


def choose_model(intent: Intent, risk: RiskLevel, settings: Settings) -> str:
    if intent == Intent.code or risk == RiskLevel.high:
        return settings.model_code
    if intent == Intent.research:
        return settings.model_research
    return settings.model_fast


def route_command(
    request: CommandRequest,
    settings: Settings | None = None,
) -> RoutingDecision:
    settings = settings or get_settings()
    intent = classify_intent(request.command)
    risk = classify_risk(request.command)
    agent, tools = AGENTS_BY_INTENT[intent]

    return RoutingDecision(
        request_id=request.request_id,
        user_command=request.command,
        intent=intent,
        risk=risk,
        agent=agent,
        model=choose_model(intent, risk, settings),
        tools=tools,
        requires_confirmation=risk != RiskLevel.low,
        budget={"max_input_tokens": 15000, "max_cost_usd": 0.05},
    )
