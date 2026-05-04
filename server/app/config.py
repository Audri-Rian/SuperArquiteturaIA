from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    jarvis_api_key: str = Field(default="", alias="JARVIS_API_KEY")
    database_url: str = Field(
        default="postgresql://jarvis:jarvis@postgres:5432/jarvis",
        alias="DATABASE_URL",
    )
    redis_url: str = Field(default="redis://redis:6379/0", alias="REDIS_URL")

    litellm_base_url: str = Field(default="http://litellm:4000", alias="LITELLM_BASE_URL")
    langsmith_project: str = Field(default="superarquitetura-ia", alias="LANGSMITH_PROJECT")

    model_orchestrator: str = Field(default="gemini-flash", alias="MODEL_ORCHESTRATOR")
    model_code: str = Field(default="claude-sonnet", alias="MODEL_CODE")
    model_research: str = Field(default="gemini-pro", alias="MODEL_RESEARCH")
    model_fast: str = Field(default="gemini-flash", alias="MODEL_FAST")
    model_fallback: str = Field(default="qwen2.5", alias="MODEL_FALLBACK")

    max_daily_cost_usd: float = Field(default=1.50, alias="MAX_DAILY_COST_USD")
    max_monthly_cost_usd: float = Field(default=12.00, alias="MAX_MONTHLY_COST_USD")


@lru_cache
def get_settings() -> Settings:
    return Settings()
