from pydantic import BaseModel

from app.schemas.commands import CommandRequest, RoutingDecision


class OrchestratorState(BaseModel):
    request: CommandRequest
    routing: RoutingDecision | None = None
    result: dict[str, str] = {}
