from abc import ABC, abstractmethod

from app.schemas.commands import RoutingDecision


class Agent(ABC):
    @abstractmethod
    async def handle(self, decision: RoutingDecision) -> dict[str, str]:
        """Handle a routed command."""
