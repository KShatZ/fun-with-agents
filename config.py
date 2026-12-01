from pydantic_settings import BaseSettings, SettingsConfigDict

class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    anthropic_api_key: str

    # -- Agent Messages -- #
    exit_message: str = "See you again soon!"

config = AppConfig()