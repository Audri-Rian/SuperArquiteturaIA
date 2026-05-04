from app.agents.base import Agent
from app.schemas.commands import RoutingDecision


class InfraAgent(Agent):
    async def handle(self, decision: RoutingDecision) -> dict[str, str]:
        return {
            "message": "Tarefa de infraestrutura roteada. Conecte SSH/Docker/Prometheus nas tools.",
            "agent": decision.agent,
        }
