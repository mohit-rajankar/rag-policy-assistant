"""
Centralized configuration via pydantic-settings.

All settings are loaded from environment variables (or .env file).
Defaults are tuned for a reasonable out-of-the-box experience.
"""

from __future__ import annotations

import os
from enum import Enum
from pathlib import Path
from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


def _sync_streamlit_secrets() -> None:
    """Import secrets from Streamlit Cloud into os.environ if available."""
    try:
        import streamlit as st
        if hasattr(st, "secrets"):
            for key, val in st.secrets.items():
                if isinstance(val, (str, int, float, bool)):
                    str_val = str(val)
                    os.environ[key] = str_val
                    os.environ[key.upper()] = str_val
                    os.environ[key.lower()] = str_val
    except Exception:
        pass


class LLMProvider(str, Enum):
    GROQ = "groq"
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    OLLAMA = "ollama"


class EmbeddingProvider(str, Enum):
    HUGGINGFACE = "huggingface"
    OPENAI = "openai"


class VectorStoreBackend(str, Enum):
    CHROMA = "chroma"
    FAISS = "faiss"


class Settings(BaseSettings):
    """Application settings — populated from env vars / .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # LLM
    llm_provider: LLMProvider = LLMProvider.GROQ

    # Groq
    groq_api_key: str = ""
    groq_model: str = "openai/gpt-oss-20b"

    # OpenAI
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_base_url: str = ""

    # Anthropic
    anthropic_api_key: str = ""
    anthropic_model: str = "claude-haiku-4-5-20251001"

    # Ollama
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3"

    # Embeddings
    embedding_provider: EmbeddingProvider = EmbeddingProvider.HUGGINGFACE
    embedding_model: str = "all-MiniLM-L6-v2"

    # Vector store
    vector_store: VectorStoreBackend = VectorStoreBackend.CHROMA
    chroma_persist_dir: str = "data/vectorstore"

    # Chunking
    chunk_size: int = Field(default=1000, ge=100, le=10000)
    chunk_overlap: int = Field(default=200, ge=0, le=2000)

    # Retrieval
    retrieval_top_k: int = Field(default=4, ge=1, le=20)

    # App
    app_host: str = "0.0.0.0"
    app_port: int = 8501
    log_level: str = "INFO"


@lru_cache
def get_settings() -> Settings:
    """Singleton accessor — cached after first call."""
    _sync_streamlit_secrets()
    return Settings()
