from app.agents.base import Agent
from app.schemas.commands import RoutingDecision


class VoiceAgent(Agent):
    async def handle(self, decision: RoutingDecision) -> dict[str, str]:
        return {
            "message": "Comando de voz interpretado. Resposta pronta para TTS.",
            "agent": decision.agent,
        }
