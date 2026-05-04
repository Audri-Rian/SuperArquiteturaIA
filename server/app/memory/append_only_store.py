from pathlib import Path

from app.memory.schemas import MemoryEntry


class AppendOnlyMemoryStore:
    def __init__(self, path: Path) -> None:
        self.path = path

    def append(self, entry: MemoryEntry) -> None:
        with self.path.open("a", encoding="utf-8") as file:
            file.write(f"\n## {entry.created_at.isoformat()} - {entry.title}\n\n")
            file.write(f"{entry.content}\n")
