
from functools import lru_cache

from pydantic import SecretStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "enterprise-ai-portfolio"
    app_env: str = "development"

    anthropic_api_key: SecretStr | None = None
    claude_model: str = "Opus 5.5"

    claude_max_tokens: int = Field(
        default=512,
        ge=1,
        le=4096
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
