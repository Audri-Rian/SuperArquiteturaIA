from app.agents import get_agent
from app.observability.token_logger import log_command
from app.orchestrator.router import route_command
from app.orchestrator.state import OrchestratorState
from app.schemas.commands import CommandRequest
from app.schemas.responses import CommandResponse


async def run_command(request: CommandRequest) -> CommandResponse:
    state = OrchestratorState(request=request)
    state.routing = route_command(request)

    agent = get_agent(state.routing.agent)
    state.result = await agent.handle(state.routing)
    log_command(state.routing, state.result)

    return CommandResponse(
        request_id=request.request_id,
        status="accepted" if state.routing.requires_confirmation else "completed",
        message=state.result.get("message", "Command processed."),
        routing=state.routing,
        data=state.result,
    )
