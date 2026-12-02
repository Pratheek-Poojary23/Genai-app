
from pydantic_settings import BaseSettings, SettingsConfigDict
# BaseSettings allows us to load configuration values from environment variables and .env files.

class Settings(BaseSettings):

    APP_NAME: str = "GenAI Local Assistant"

    OLLAMA_BASE_URL: str = "http://localhost:11434"

    OLLAMA_MODEL: str = "qwen3:4b"

    OLLAMA_TIMEOUT: float = 180.0
    CHAT_HISTORY_LIMIT: int = 10

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
