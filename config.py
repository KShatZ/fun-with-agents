from pydantic_settings import BaseSettings, SettingsConfigDict

class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    anthropic_api_key: str

    # -- Agent Configs -- #
    model: str = "claude-haiku-5-5"
    max_token_output: int = 1024

    # -- CLI Messages -- #
    user_input_prefix: str = "\033[36mYou: \033[0m"
    claude_output_prefix: str = "\033[31mClaude: \033[0m"
    exit_message: str = "See you again soon!"

config = AppConfig()