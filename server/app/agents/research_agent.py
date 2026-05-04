from app.agents.base import Agent
from app.schemas.commands import RoutingDecision


class ResearchAgent(Agent):
    async def handle(self, decision: RoutingDecision) -> dict[str, str]:
        return {
            "message": "Pesquisa roteada. O provider web/API entra aqui.",
            "agent": decision.agent,
        }
