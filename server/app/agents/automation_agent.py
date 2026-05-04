from app.agents.base import Agent
from app.schemas.commands import RoutingDecision


class AutomationAgent(Agent):
    async def handle(self, decision: RoutingDecision) -> dict[str, str]:
        return {
            "message": "Automacao recebida. Integre aqui n8n/webhooks no proximo passo.",
            "agent": decision.agent,
        }
