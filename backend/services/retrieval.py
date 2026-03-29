"""
Retrieval Service
Hybrid retrieval (dense + BM25) with reranking
"""

from typing import List, Dict, Any, Optional
from sentence_transformers import CrossEncoder
from pymilvus import Collection
from elasticsearch import AsyncElasticsearch

from codegraph.core.config import get_settings

settings = get_settings()


class RetrievalService:
    """Handles hybrid retrieval and reranking"""
    
    def __init__(self):
        self.embedding_model = None
        self.reranker = CrossEncoder(settings.RERANKER_MODEL)
        self.milvus_collection = None
        self.elasticsearch_client = None
    
    async def hybrid_retrieve(
        self,
        query: str,
        filters: Optional[Dict[str, Any]] = None,
        top_k: int = 100,
    ) -> List[Dict[str, Any]]:
        """
        Hybrid retrieval: dense (embeddings) + lexical (BM25)
        
        Args:
            query: Search query
            filters: Metadata filters (language, owner_team, etc.)
            top_k: Number of results to retrieve
        
        Returns:
            List of retrieved documents with scores
        """
        # Get dense results from Milvus
        dense_results = await self._dense_search(query, filters, top_k)
        
        # Get lexical results from Elasticsearch
        lexical_results = await self._lexical_search(query, filters, top_k)
        
        # Reciprocal Rank Fusion (RRF)
        fused_results = self._reciprocal_rank_fusion(
            [dense_results, lexical_results],
            k=60,
        )
        
        return fused_results[:top_k]
    
    async def _dense_search(
        self,
        query: str,
        filters: Optional[Dict[str, Any]],
        top_k: int,
    ) -> List[Dict[str, Any]]:
        """Dense vector search using Milvus"""
        # Embed query
        query_vector = self._embed_text(query)
        
        # Build filter expression
        filter_expr = self._build_filter_expr(filters) if filters else None
        
        # Search Milvus
        # search_params = {"metric_type": "COSINE", "params": {"ef": 128}}
        # results = self.milvus_collection.search(...)
        
        # Placeholder
        return []
    
    async def _lexical_search(
        self,
        query: str,
        filters: Optional[Dict[str, Any]],
        top_k: int,
    ) -> List[Dict[str, Any]]:
        """BM25 lexical search using Elasticsearch"""
        # Build Elasticsearch query
        # body = {
        #     "query": {
        #         "bool": {
        #             "must": [{"multi_match": {...}}],
        #             "filter": [...] if filters else []
        #         }
        #     }
        # }
        # results = await self.elasticsearch_client.search(...)
        
        # Placeholder
        return []
    
    def _reciprocal_rank_fusion(
        self,
        result_lists: List[List[Dict[str, Any]]],
        k: int = 60,
    ) -> List[Dict[str, Any]]:
        """
        Reciprocal Rank Fusion (RRF)
        Score = sum(1 / (k + rank_i)) for each result list
        """
        fused_scores = {}
        
        for result_list in result_lists:
            for rank, doc in enumerate(result_list, start=1):
                doc_id = doc["id"]
                score = 1.0 / (k + rank)
                
                if doc_id in fused_scores:
                    fused_scores[doc_id]["score"] += score
                else:
                    fused_scores[doc_id] = {**doc, "score": score}
        
        # Sort by fused score
        sorted_results = sorted(
            fused_scores.values(),
            key=lambda x: x["score"],
            reverse=True,
        )
        
        return sorted_results
    
    async def rerank(
        self,
        query: str,
        documents: List[Dict[str, Any]],
        top_k: int = 12,
    ) -> List[Dict[str, Any]]:
        """
        Rerank documents using cross-encoder
        
        Args:
            query: Search query
            documents: Documents to rerank
            top_k: Number of top results to return
        
        Returns:
            Reranked documents
        """
        # Prepare pairs for cross-encoder
        pairs = [(query, doc["content"]) for doc in documents]
        
        # Get scores from reranker
        scores = self.reranker.predict(pairs, batch_size=32)
        
        # Combine scores with documents
        for doc, score in zip(documents, scores):
            doc["rerank_score"] = float(score)
        
        # Sort by rerank score
        reranked = sorted(documents, key=lambda x: x["rerank_score"], reverse=True)
        
        return reranked[:top_k]
    
    def _embed_text(self, text: str) -> List[float]:
        """Embed text using embedding model"""
        # self.embedding_model.encode(text)
        return []
    
    def _build_filter_expr(self, filters: Dict[str, Any]) -> str:
        """Build Milvus filter expression from filters dict"""
        # Convert filters to Milvus expression
        # e.g., {"language": "python"} -> "language == 'python'"
        return ""
