from pathlib import Path

from app.memory.append_only_store import AppendOnlyMemoryStore


def get_memory_palace_store(path: str) -> AppendOnlyMemoryStore:
    return AppendOnlyMemoryStore(Path(path))
