from fastapi import APIRouter, Depends

from app.middleware.auth import require_api_key
from app.orchestrator.graph import run_command
from app.schemas.commands import CommandRequest
from app.schemas.responses import CommandResponse


router = APIRouter(prefix="/commands", tags=["commands"], dependencies=[Depends(require_api_key)])


@router.post("", response_model=CommandResponse)
async def create_command(payload: CommandRequest) -> CommandResponse:
    return await run_command(payload)
