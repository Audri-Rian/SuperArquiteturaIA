class PostgresTool:
    async def execute(self, query: str, params: tuple = ()) -> None:
        raise NotImplementedError("Implementar pool PostgreSQL.")
