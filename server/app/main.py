from fastapi import FastAPI

from app.api.commands import router as commands_router
from app.api.health import router as health_router


app = FastAPI(
    title="Jarvis API",
    version="0.1.0",
    description="API Gateway do ecossistema SuperArquiteturaIA.",
)

app.include_router(health_router)
app.include_router(commands_router)
