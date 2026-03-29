FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY pyproject.toml .
RUN pip install --no-cache-dir -e .

# Copy application code
COPY backend/ ./backend/

# Run Celery worker
CMD ["celery", "-A", "backend.workers.tasks", "worker", "--loglevel=info"]
