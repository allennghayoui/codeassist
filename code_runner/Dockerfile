# Code-runner service image (design §11/§12, container-first isolation).
#
# Pin the base by digest at build time, e.g.:
#   FROM python:3.12-slim@sha256:<digest>
# (tag used here for readability; the design §8 requires digest pinning + a
# hash-locked requirements file before production.)
FROM python:3.12-slim

# Faithful, reproducible runtime for student code (design §2.4).
ENV PYTHONHASHSEED=0 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    TZ=UTC \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    # The supervisor relies on rlimits; the surrounding container (compose:
    # network:none, read-only, cap-drop ALL) is the isolation boundary.
    RUNNER_SANDBOX=none \
    RUNNER_PYTHON_BIN=/usr/local/bin/python \
    RUNNER_WORKDIR_ROOT=/sandbox \
    RUNNER_MAX_CONCURRENCY=4

WORKDIR /app

COPY requirements.txt ./
RUN pip install -r requirements.txt

COPY runner/ ./runner/

# Non-root execution identity. /sandbox is the per-run scratch root; compose
# mounts it as a writable tmpfs (the rest of the rootfs is read-only).
RUN useradd --uid 10001 --user-group --no-create-home --shell /usr/sbin/nologin runner \
    && mkdir -p /sandbox \
    && chown runner:runner /sandbox
USER runner

EXPOSE 8000

# Single uvicorn process; concurrency is bounded inside the app by the semaphore.
CMD ["uvicorn", "runner.api:app", "--host", "0.0.0.0", "--port", "8000"]
