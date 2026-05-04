from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class CommandSource(StrEnum):
    notebook = "notebook"
    mobile = "mobile"
    n8n = "n8n"
    api = "api"


class Intent(StrEnum):
    automation = "automation"
    code = "code"
    infra = "infra"
    research = "research"
    voice = "voice"
    memory = "memory"


class RiskLevel(StrEnum):
    low = "low"
    medium = "medium"
    high = "high"


class CommandRequest(BaseModel):
    command: str = Field(min_length=1)
    source: CommandSource = CommandSource.api
    request_id: UUID = Field(default_factory=uuid4)
    context: dict[str, str] = Field(default_factory=dict)


class RoutingDecision(BaseModel):
    request_id: UUID
    user_command: str
    intent: Intent
    risk: RiskLevel
    agent: str
    model: str
    tools: list[str] = Field(default_factory=list)
    requires_confirmation: bool = False
    budget: dict[str, float | int] = Field(default_factory=dict)
