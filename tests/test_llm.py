"""Tests for LLM factory module."""

from langchain_groq import ChatGroq

from src.core.config import LLMProvider, Settings
from src.core.llm import build_llm


def test_build_llm_groq():
    """build_llm should return ChatGroq when provider is groq."""
    settings = Settings(
        llm_provider=LLMProvider.GROQ,
        groq_api_key="gsk_test_key",
        groq_model="llama-3.1-8b-instant",
    )
    llm = build_llm(settings)
    assert isinstance(llm, ChatGroq)
    assert llm.model_name == "llama-3.1-8b-instant"
