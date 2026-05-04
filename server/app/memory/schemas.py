from datetime import datetime

from pydantic import BaseModel, Field


class MemoryEntry(BaseModel):
    title: str
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    source: str = "jarvis"
