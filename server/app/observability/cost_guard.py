from app.config import Settings


def within_budget(current_daily_cost: float, current_monthly_cost: float, settings: Settings) -> bool:
    return (
        current_daily_cost <= settings.max_daily_cost_usd
        and current_monthly_cost <= settings.max_monthly_cost_usd
    )
