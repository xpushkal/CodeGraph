"""
Indexing Request/Response Models
"""

from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime
from enum import Enum


class IndexStatus(str, Enum):
    """Indexing job status"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class IndexRequest(BaseModel):
    """Repository indexing request"""
    repo_url: str
    branch: Optional[str] = "main"
    incremental: bool = False
    languages: Optional[List[str]] = None


class IndexResponse(BaseModel):
    """Indexing job response"""
    job_id: str
    status: IndexStatus
    message: str
    estimated_time_minutes: Optional[int] = None


class IndexStats(BaseModel):
    """Repository index statistics"""
    repo_id: str
    total_files: int
    total_loc: int
    total_symbols: int
    languages: Dict[str, int]
    last_indexed: datetime
    index_size_mb: float
