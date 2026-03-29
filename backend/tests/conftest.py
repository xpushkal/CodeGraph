"""
Pytest configuration and fixtures
"""

import pytest
from fastapi.testclient import TestClient
from backend.main import app


@pytest.fixture
def client():
    """FastAPI test client"""
    return TestClient(app)


@pytest.fixture
def mock_llm_response():
    """Mock LLM response"""
    return {
        "text": "This is a test answer",
        "confidence": "HIGH",
        "citations": [],
        "latency_ms": 100,
        "tokens_used": 50,
    }
