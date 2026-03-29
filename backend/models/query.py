"""
Query Request/Response Models
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum


class QueryIntent(str, Enum):
    """Query intent classification"""
    LOCATION = "location"
    EXPLANATION = "explanation"
    IMPACT = "impact"


class Confidence(str, Enum):
    """Answer confidence level"""
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class Citation(BaseModel):
    """Source citation"""
    file: str
    lines: Optional[List[int]] = None
    section: Optional[str] = None
    excerpt: Optional[str] = None


class QueryRequest(BaseModel):
    """Query request from user"""
    query: str = Field(..., min_length=3, max_length=500)
    filters: Optional[Dict[str, Any]] = None
    intent: Optional[QueryIntent] = None


class QueryResponse(BaseModel):
    """Query response with answer and metadata"""
    query_id: str
    answer: str
    confidence: Confidence
    citations: List[Citation]
    metadata: Dict[str, Any]


class ImpactAnalysisRequest(BaseModel):
    """Impact analysis request"""
    file_path: str
    symbol: str
    change_description: Optional[str] = None


class AffectedEntity(BaseModel):
    """Entity affected by code change"""
    type: str  # function, class, file
    name: str
    file: str
    line: int
    risk: str  # LOW, MEDIUM, HIGH, CRITICAL
    reason: Optional[str] = None


class ImpactAnalysisResponse(BaseModel):
    """Impact analysis results"""
    change_summary: str
    risk_level: str
    affected_entities: List[AffectedEntity]
    test_coverage: Dict[str, Any]
    migration_plan: List[str]
    rollout_strategy: Optional[Dict[str, Any]] = None
    citations: List[Citation]
    confidence: Confidence
