from app.agents.base import Agent
from app.schemas.commands import RoutingDecision


class CodeAgent(Agent):
    async def handle(self, decision: RoutingDecision) -> dict[str, str]:
        return {
            "message": "Tarefa de codigo roteada. A execucao real deve exigir plano e confirmacao quando houver risco.",
            "agent": decision.agent,
        }
