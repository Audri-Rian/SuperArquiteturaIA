from uuid import UUID

from pydantic import BaseModel

from app.schemas.commands import RoutingDecision


class CommandResponse(BaseModel):
    request_id: UUID
    status: str
    message: str
    routing: RoutingDecision
    data: dict[str, str] = {}
