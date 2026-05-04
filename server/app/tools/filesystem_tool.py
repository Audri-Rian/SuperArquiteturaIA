from pathlib import Path


class FilesystemTool:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()

    def resolve_safe_path(self, relative_path: str) -> Path:
        path = (self.root / relative_path).resolve()
        if self.root not in path.parents and path != self.root:
            raise ValueError("Path fora da raiz permitida.")
        return path
