"""
Database Connection Management
Initialize and manage connections to all databases
"""

from typing import Optional
from pymilvus import connections as milvus_connections
from elasticsearch import AsyncElasticsearch
from neo4j import AsyncGraphDatabase
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from codegraph.core.config import get_settings

settings = get_settings()

# Global database connections
postgres_engine: Optional[Any] = None
redis_client: Optional[Any] = None
milvus_client: Optional[Any] = None
neo4j_driver: Optional[Any] = None
elasticsearch_client: Optional[AsyncElasticsearch] = None


async def init_databases() -> None:
    """Initialize all database connections"""
    global postgres_engine, redis_client, milvus_client, neo4j_driver, elasticsearch_client
    
    # PostgreSQL
    postgres_engine = create_async_engine(
        settings.POSTGRES_URL,
        echo=settings.DEBUG,
        pool_size=10,
        max_overflow=20,
    )
    
    # Redis
    import redis.asyncio as aioredis
    redis_client = await aioredis.from_url(settings.REDIS_URL)
    
    # Milvus
    milvus_connections.connect(
        alias="default",
        host=settings.MILVUS_HOST,
        port=settings.MILVUS_PORT,
    )
    
    # Neo4j
    neo4j_driver = AsyncGraphDatabase.driver(
        settings.NEO4J_URL,
        auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD),
    )
    
    # Elasticsearch
    elasticsearch_client = AsyncElasticsearch([settings.ELASTICSEARCH_URL])
    
    print("✓ All databases initialized")


async def close_databases() -> None:
    """Close all database connections"""
    if postgres_engine:
        await postgres_engine.dispose()
    if redis_client:
        await redis_client.close()
    if milvus_client:
        milvus_connections.disconnect("default")
    if neo4j_driver:
        await neo4j_driver.close()
    if elasticsearch_client:
        await elasticsearch_client.close()
    
    print("✓ All databases closed")


# Dependency for FastAPI
async def get_postgres_session() -> AsyncSession:
    """Get PostgreSQL session"""
    async_session = sessionmaker(
        postgres_engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session
