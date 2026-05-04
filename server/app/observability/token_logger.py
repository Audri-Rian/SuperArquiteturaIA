from app.schemas.commands import RoutingDecision


def log_command(decision: RoutingDecision, result: dict[str, str]) -> None:
    print(
        {
            "request_id": str(decision.request_id),
            "intent": decision.intent,
            "agent": decision.agent,
            "model": decision.model,
            "status": result.get("status", "ok"),
        }
    )
