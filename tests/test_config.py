"""Tests for configuration module."""

import os
from unittest.mock import patch

from src.core.config import Settings, LLMProvider, VectorStoreBackend


def test_default_settings():
    """Settings should have sensible defaults."""
    settings = Settings()
    assert settings.llm_provider == LLMProvider.GROQ
    assert settings.vector_store == VectorStoreBackend.CHROMA
    assert settings.chunk_size == 1000
    assert settings.chunk_overlap == 200
    assert settings.retrieval_top_k == 4


def test_settings_from_env():
    """Settings should pick up environment variables."""
    with patch.dict(os.environ, {"LLM_PROVIDER": "groq", "CHUNK_SIZE": "500", "GROQ_API_KEY": "test-key"}):
        settings = Settings()
        assert settings.llm_provider == LLMProvider.GROQ
        assert settings.groq_api_key == "test-key"
        assert settings.chunk_size == 500


def test_llm_provider_enum():
    """LLM provider enum should support groq."""
    assert LLMProvider("groq") == LLMProvider.GROQ


def test_vector_store_enum():
    """Both vector store backends should be valid."""
    assert VectorStoreBackend("chroma") == VectorStoreBackend.CHROMA
    assert VectorStoreBackend("faiss") == VectorStoreBackend.FAISS
