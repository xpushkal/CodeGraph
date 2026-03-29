"""
Unit tests for retrieval service
"""

import pytest
from backend.services.retrieval import RetrievalService


@pytest.mark.asyncio
async def test_hybrid_retrieve():
    """Test hybrid retrieval"""
    service = RetrievalService()
    
    results = await service.hybrid_retrieve(
        query="authentication logic",
        filters={"language": "python"},
        top_k=10,
    )
    
    assert isinstance(results, list)


def test_reciprocal_rank_fusion():
    """Test RRF fusion"""
    service = RetrievalService()
    
    list1 = [{"id": "a", "score": 0.9}, {"id": "b", "score": 0.8}]
    list2 = [{"id": "b", "score": 0.95}, {"id": "c", "score": 0.7}]
    
    fused = service._reciprocal_rank_fusion([list1, list2], k=60)
    
    assert fused[0]["id"] == "b"  # Should rank highest (in both lists)
