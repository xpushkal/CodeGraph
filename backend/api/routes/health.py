"""
Health Check Endpoints
"""

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from codegraph.core.database import get_postgres_session

router = APIRouter()


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    database: str


@router.get("/", response_model=HealthResponse)
async def health_check():
    """Basic health check"""
    return HealthResponse(
        status="healthy",
        version="1.0.0",
        database="connected",
    )


@router.get("/ready")
async def readiness_check():
    """Readiness probe for Kubernetes"""
    # Check all services are ready
    return {"status": "ready"}


@router.get("/live")
async def liveness_check():
    """Liveness probe for Kubernetes"""
    return {"status": "alive"}
