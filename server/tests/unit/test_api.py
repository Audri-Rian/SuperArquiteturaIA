import asyncio

from app.api.health import health
from app.orchestrator.graph import run_command
from app.schemas.commands import CommandRequest


def test_health() -> None:
    assert asyncio.run(health()) == {"status": "ok"}


def test_post_command() -> None:
    response = asyncio.run(run_command(CommandRequest(command="verifica o status dos servidores")))
    assert response.routing.intent == "infra"
