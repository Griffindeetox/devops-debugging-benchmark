#!/usr/bin/env bash
set -euo pipefail

export DEPLOY_CONFIG=/app/deployment_config.yaml

uvicorn app:app --host 0.0.0.0 --port 8000
