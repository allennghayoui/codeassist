FROM python:3.14-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Build tools for asyncpg + libpq for any
# Postgres client lib that links against it.
# curl is used by the compose healthcheck
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        gcc \
        libpq-dev \
        curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python deps in a separate layer so source changes don't invalidate it.
COPY requirements.txt ./
RUN pip install -r requirements.txt

# Source is mounted from the host at runtime (see docker-compose.dev.yml).
# We deliberately don't COPY src/ - the volume mount would overwrite it anyway.
# and skipping the copy keeps the build cache hot when only source changes.

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload", "--reload-dir", "/app"]