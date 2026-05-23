from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    port: int = 3000
    hermes_api_token: str | None = None
    route_confidence_file: float = 0.88
    route_confidence_lead: float = 0.82
    route_confidence_info: float = 0.65

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="",
        case_sensitive=False,
    )


settings = Settings()
