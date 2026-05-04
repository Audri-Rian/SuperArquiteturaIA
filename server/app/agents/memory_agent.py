from app.agents.base import Agent
from app.schemas.commands import RoutingDecision


class MemoryAgent(Agent):
    async def handle(self, decision: RoutingDecision) -> dict[str, str]:
        return {
            "message": "Memoria roteada. Persistencia append-only sera conectada em memory/.",
            "agent": decision.agent,
        }
