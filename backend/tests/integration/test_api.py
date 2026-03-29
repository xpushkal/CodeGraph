"""
Integration tests for API endpoints
"""

import pytest
from fastapi.testclient import TestClient


def test_health_check(client):
    """Test health endpoint"""
    response = client.get("/health/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_query_endpoint(client):
    """Test query endpoint"""
    response = client.post(
        "/api/v1/query/ask",
        json={"query": "Where is authentication implemented?"},
    )
    
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert "confidence" in data
    assert "citations" in data
