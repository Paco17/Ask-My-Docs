#Settings
from functools import lru_cache
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    azure_openai_endpoint: str
    azure_openai_api_key: SecretStr

@lru_cache
def get_settings() -> Settings:
    return Settings()