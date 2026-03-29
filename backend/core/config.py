"""
Application Configuration
Manages environment variables and settings
"""

from functools import lru_cache
from typing import List
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings from environment variables"""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )
    
    # API Settings
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_WORKERS: int = 4
    DEBUG: bool = False
    CORS_ORIGINS: List[str] = ["*"]
    
    # Database URLs
    POSTGRES_URL: str
    REDIS_URL: str
    MILVUS_HOST: str = "localhost"
    MILVUS_PORT: int = 19530
    NEO4J_URL: str
    NEO4J_USER: str = "neo4j"
    NEO4J_PASSWORD: str
    ELASTICSEARCH_URL: str
    
    # LLM Settings
    LLM_MODEL: str = "meta-llama/Meta-Llama-3.1-8B-Instruct"
    LLM_MAX_TOKENS: int = 1024
    LLM_TEMPERATURE: float = 0.1
    EMBEDDING_MODEL: str = "BAAI/bge-base-en-v1.5"
    RERANKER_MODEL: str = "BAAI/bge-reranker-v2-m3"
    
    # Security
    SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_MINUTES: int = 1440
    
    # Feature Flags
    ENABLE_CACHING: bool = True
    ENABLE_TELEMETRY: bool = True
    LOG_LEVEL: str = "INFO"
    
    # Retrieval Settings
    RETRIEVAL_TOP_K: int = 100
    RERANK_TOP_K: int = 12
    MAX_CONTEXT_TOKENS: int = 8000


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()
