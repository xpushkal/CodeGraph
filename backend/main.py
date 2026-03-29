"""
CodeGraph API Server
Main FastAPI application entry point
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import make_asgi_app

from codegraph.api.routes import query, indexing, health
from codegraph.core.config import get_settings
from codegraph.core.database import init_databases, close_databases

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    await init_databases()
    yield
    # Shutdown
    await close_databases()


# Create FastAPI app
app = FastAPI(
    title="CodeGraph API",
    description="AI-powered architecture navigator for monorepos",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount Prometheus metrics
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

# Include routers
app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(query.router, prefix="/api/v1/query", tags=["query"])
app.include_router(indexing.router, prefix="/api/v1/index", tags=["indexing"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "CodeGraph API",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG,
        workers=settings.API_WORKERS if not settings.DEBUG else 1,
    )
