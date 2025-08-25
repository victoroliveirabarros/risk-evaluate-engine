#!/bin/bash
cd /app || exit 1 \
&& export PYTHONDONTWRITEBYTECODE=1 \
&& poetry install \
&& poetry run gunicorn "src.app:create_app()" \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8070 \
    --workers 1 \
    --log-level info \
    --access-logfile - \
    --graceful-timeout 30 \
    --timeout 60 \