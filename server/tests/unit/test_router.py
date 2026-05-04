from app.orchestrator.router import classify_intent, classify_risk
from app.schemas.commands import Intent, RiskLevel


def test_classifies_infra_status_command() -> None:
    assert classify_intent("verifica o status dos servidores") == Intent.infra


def test_classifies_code_command() -> None:
    assert classify_intent("corrige esse bug no repo") == Intent.code


def test_destructive_command_is_high_risk() -> None:
    assert classify_risk("apaga os containers antigos") == RiskLevel.high
