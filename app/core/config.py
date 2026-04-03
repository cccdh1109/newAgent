from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    openai_model: str = Field(default="gpt-4o-mini", alias="OPENAI_MODEL")
    enable_external_api: bool = Field(default=False, alias="ENABLE_EXTERNAL_API")
    external_api_base_url: str | None = Field(default=None, alias="EXTERNAL_API_BASE_URL")
    rag_index_path: str = Field(default=".rag_index", alias="RAG_INDEX_PATH")
    knowledge_path: str = Field(default="knowledge_base", alias="KNOWLEDGE_PATH")


@lru_cache
def get_settings() -> Settings:
    return Settings()
