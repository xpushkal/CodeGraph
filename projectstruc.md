# CodeGraph - Complete Project Structure Overview

## 📦 Package Contents

This archive contains the complete, production-ready codebase for **CodeGraph** - an AI-powered architecture navigator for large monorepos.

## 📁 Project Structure

```
codegraph/
├── backend/                      # Python FastAPI backend
│   ├── api/                     # API routes and middleware
│   │   ├── routes/
│   │   │   ├── health.py       # Health check endpoints
│   │   │   ├── query.py        # Query/search endpoints
│   │   │   └── indexing.py     # Repository indexing endpoints
│   │   └── middleware/         # Custom middleware (auth, logging)
│   │
│   ├── core/                    # Core application logic
│   │   ├── config.py           # Configuration management (env vars)
│   │   ├── database.py         # Database connection management
│   │   └── security.py         # Authentication & authorization
│   │
│   ├── models/                  # Pydantic data models
│   │   ├── query.py            # Query request/response models
│   │   └── indexing.py         # Indexing models
│   │
│   ├── services/                # Business logic services
│   │   ├── retrieval.py        # Hybrid retrieval (dense + BM25 + reranking)
│   │   ├── llm.py              # LLM inference (vLLM + Llama)
│   │   ├── graph.py            # Neo4j graph operations
│   │   ├── indexing/           # Code parsing and indexing
│   │   └── evaluation/         # RAGAS evaluation metrics
│   │
│   ├── workers/                 # Celery background tasks
│   │   └── tasks.py            # Indexing jobs, embedding updates
│   │
│   ├── tests/                   # Test suite
│   │   ├── unit/               # Unit tests
│   │   ├── integration/        # Integration tests
│   │   └── e2e/                # End-to-end tests
│   │
│   └── main.py                  # FastAPI application entry point
│
├── cli/                         # Command-line interface
│   ├── main.py                 # Typer CLI application
│   └── commands/               # CLI command modules
│
├── frontend/                    # Frontend applications
│   └── vscode-extension/       # VS Code extension
│       ├── src/
│       │   ├── components/     # React components
│       │   ├── services/       # API client services
│       │   └── extension.ts    # Extension entry point
│       └── package.json
│
├── infrastructure/              # Infrastructure as Code
│   ├── docker/
│   │   ├── api/Dockerfile      # API container
│   │   └── worker/Dockerfile   # Worker container
│   │
│   ├── kubernetes/             # K8s manifests
│   │   ├── base/               # Base deployments
│   │   └── overlays/           # Environment-specific configs
│   │
│   ├── terraform/              # Cloud infrastructure (AWS/GCP)
│   └── scripts/                # Deployment scripts
│
├── docs/                        # Documentation
│   ├── api/                    # API documentation
│   ├── architecture/           # System design docs
│   └── guides/                 # User guides
│
├── pyproject.toml              # Python package configuration
├── docker-compose.yml          # Local development stack
├── .env.example                # Environment variables template
├── .gitignore                  # Git ignore rules
├── LICENSE                     # MIT License
├── Makefile                    # Convenience commands
└── README.md                   # Main README
```

## 🚀 Quick Start Guide

### **Prerequisites**

- Python 3.11+
- Docker & Docker Compose
- Node.js 18+ (for VS Code extension)
- Git

### **1. Clone and Setup**

```bash
# Extract archive
tar -xzf codegraph-complete-project.tar.gz
cd codegraph/

# Copy environment template
cp .env.example .env

# Edit .env with your settings
nano .env
```

### **2. Start Infrastructure (Docker)**

```bash
# Start all databases and services
make docker-up

# This starts:
# - PostgreSQL (metadata)
# - Redis (cache)
# - Milvus (vector DB)
# - Neo4j (graph DB)
# - Elasticsearch (BM25 search)
# - RabbitMQ (message queue)
```

### **3. Install Dependencies**

```bash
# Install Python dependencies
make install

# Or manually:
pip install -e ".[dev]"
```

### **4. Run Development Server**

```bash
# Start FastAPI server
make dev

# Or manually:
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### **5. Access the API**

- **API Docs (Swagger)**: http://localhost:8000/docs
- **API Redoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health/

### **6. Run Tests**

```bash
# Run full test suite
make test

# Run specific tests
pytest backend/tests/unit/test_retrieval.py -v
```

## 📝 Key Files Explained

### **Backend Core Files**

#### `backend/main.py`
- FastAPI application entry point
- Configures routers, middleware, CORS
- Lifespan events (startup/shutdown)

#### `backend/core/config.py`
- Centralized configuration using Pydantic Settings
- Loads from .env file
- Type-safe environment variables

#### `backend/core/database.py`
- Database connection pooling
- Async SQLAlchemy engine (PostgreSQL)
- Redis, Milvus, Neo4j, Elasticsearch clients
- Connection lifecycle management

### **Service Layer**

#### `backend/services/retrieval.py`
- **Hybrid Retrieval**: Combines dense (Milvus) + lexical (Elasticsearch) search
- **Reciprocal Rank Fusion (RRF)**: Merges results from multiple retrievers
- **Reranking**: Cross-encoder reranker for precision boost

#### `backend/services/llm.py`
- **vLLM Integration**: High-throughput LLM inference
- **Prompt Engineering**: System prompts with citation requirements
- **Confidence Scoring**: Heuristic-based confidence levels
- **Citation Extraction**: Parse citations from LLM output

#### `backend/services/graph.py`
- **Neo4j Integration**: Cypher query execution
- **Dependency Traversal**: Multi-hop graph traversals
- **Call Path Analysis**: Find paths between code entities

### **API Routes**

#### `backend/api/routes/query.py`
- `POST /api/v1/query/ask` - Natural language queries
- `POST /api/v1/query/impact` - Change impact analysis
- Returns structured JSON with citations

#### `backend/api/routes/indexing.py`
- `POST /api/v1/index/` - Start repository indexing
- `GET /api/v1/index/{job_id}` - Check job status
- `GET /api/v1/index/stats/{repo_id}` - Get index statistics

### **Background Workers**

#### `backend/workers/tasks.py`
- **Celery Tasks**: Async background processing
- `index_repository`: Clone repo → parse → embed → store
- `update_embeddings`: Re-embed changed files
- Distributed across multiple worker processes

### **Data Models**

#### `backend/models/query.py`
```python
class QueryRequest(BaseModel):
    query: str              # User question
    filters: Optional[Dict] # Metadata filters
    intent: Optional[str]   # location/explanation/impact

class QueryResponse(BaseModel):
    query_id: str
    answer: str
    confidence: str         # HIGH/MEDIUM/LOW
    citations: List[Citation]
    metadata: Dict
```

## 🛠️ Development Workflows

### **Add a New API Endpoint**

1. **Create route function** in `backend/api/routes/`
2. **Define Pydantic models** in `backend/models/`
3. **Implement business logic** in `backend/services/`
4. **Add tests** in `backend/tests/`
5. **Document** in `docs/api/`

### **Add a New Background Task**

1. **Define Celery task** in `backend/workers/tasks.py`
2. **Call with `.delay()`** from API routes
3. **Monitor** with Celery Flower or logs

### **Extend Language Support**

1. **Add tree-sitter grammar** to dependencies
2. **Update language detection** in indexing service
3. **Add language-specific parsing rules**

## 🧪 Testing Strategy

### **Unit Tests** (`backend/tests/unit/`)
- Test individual functions/classes in isolation
- Mock external dependencies (DB, LLM, APIs)
- Fast execution (<1s per test)

### **Integration Tests** (`backend/tests/integration/`)
- Test API endpoints end-to-end
- Use TestClient (no real HTTP)
- Mock external services, use real DB

### **E2E Tests** (`backend/tests/e2e/`)
- Full system tests with real dependencies
- Docker Compose test environment
- Slower but highest confidence

### **Running Tests**

```bash
# All tests
make test

# Unit only (fast)
pytest backend/tests/unit/ -v

# With coverage report
pytest --cov=backend --cov-report=html

# Specific test
pytest backend/tests/unit/test_retrieval.py::test_hybrid_retrieve -v
```

## 📊 Monitoring & Observability

### **Prometheus Metrics** (http://localhost:8000/metrics)
- Request count, latency, error rate
- Custom business metrics (queries/sec, retrieval time)

### **OpenTelemetry Tracing**
- Distributed tracing across services
- Export to Jaeger for visualization

### **Logging**
- Structured JSON logs
- Centralized logging with ELK stack (optional)

## 🔒 Security Considerations

### **Authentication**
- JWT-based auth (configurable in settings)
- Token expiration and refresh

### **Authorization**
- Role-Based Access Control (RBAC)
- Team-based filtering at retrieval time

### **Data Privacy**
- Multi-tenant isolation (namespace per org)
- Encrypted at rest (DB-level)
- TLS for all connections

### **Secrets Management**
- Never commit `.env` to git
- Use Kubernetes Secrets in production
- Rotate credentials regularly

## 📦 Deployment Options

### **Option 1: Docker Compose (Development)**
```bash
make docker-up
```
- All services in containers
- Easy local development
- Not production-ready

### **Option 2: Kubernetes (Production)**
```bash
kubectl apply -k infrastructure/kubernetes/overlays/production/
```
- Auto-scaling, load balancing
- Health checks and rolling updates
- Production-grade

### **Option 3: Cloud Managed (AWS/GCP)**
- Use Terraform configs in `infrastructure/terraform/`
- Managed databases (RDS, Cloud SQL)
- EKS/GKE for Kubernetes

## 🔧 Configuration

### **Environment Variables** (`.env`)

| Variable | Description | Default |
|----------|-------------|---------|
| `API_HOST` | API server host | `0.0.0.0` |
| `API_PORT` | API server port | `8000` |
| `POSTGRES_URL` | PostgreSQL connection | Required |
| `REDIS_URL` | Redis connection | Required |
| `MILVUS_HOST` | Milvus host | `localhost` |
| `NEO4J_URL` | Neo4j bolt URL | Required |
| `LLM_MODEL` | LLM model name | `meta-llama/Meta-Llama-3.1-8B-Instruct` |
| `EMBEDDING_MODEL` | Embedding model | `BAAI/bge-base-en-v1.5` |
| `SECRET_KEY` | JWT secret | Required |

## 🐛 Troubleshooting

### **Issue: Milvus connection failed**
```bash
# Check Milvus is running
docker ps | grep milvus

# Check logs
docker logs milvus-standalone
```

### **Issue: Import errors**
```bash
# Ensure package is installed in editable mode
pip install -e .

# Check PYTHONPATH
export PYTHONPATH=/path/to/codegraph:$PYTHONPATH
```

### **Issue: Tests failing**
```bash
# Run with verbose output
pytest -vvs backend/tests/unit/test_retrieval.py

# Check test database is clean
docker-compose down -v  # Remove volumes
docker-compose up -d
```

## 📚 Additional Resources

- **API Documentation**: http://localhost:8000/docs
- **Architecture Docs**: `docs/architecture/system-design.md`
- **User Guides**: `docs/guides/`
- **Contributing**: `CONTRIBUTING.md`

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

### **Code Standards**
- **Formatting**: Black (line length 100)
- **Linting**: Ruff
- **Type Hints**: mypy strict mode
- **Tests**: Required for new features

## 📄 License

This project is licensed under the MIT License - see `LICENSE` file.

## 🙋 Support

- **Issues**: https://github.com/codegraph/codegraph/issues
- **Discussions**: https://github.com/codegraph/codegraph/discussions
- **Email**: support@codegraph.dev
- **Discord**: https://discord.gg/codegraph

---

## 🎯 Next Steps

1. **Review Documentation**: Read `README.md` and `docs/architecture/system-design.md`
2. **Setup Development Environment**: Run `make docker-up && make install`
3. **Explore API**: Open http://localhost:8000/docs
4. **Run Tests**: Execute `make test`
5. **Build Something**: Start with CLI tool in `cli/main.py`

**Happy Coding! 🚀**