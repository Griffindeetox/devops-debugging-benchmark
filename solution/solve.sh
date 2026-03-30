#!/bin/bash

# Use this file to solve the task.

#!/usr/bin/env bash
set -euo pipefail

python /solution/fix_task.py
bash /app/start.sh > /tmp/service.log 2>&1 &
SERVER_PID=$!

cleanup() {
  kill "$SERVER_PID" >/dev/null 2>&1 || true
}
trap cleanup EXIT

python - <<'PY'
import time
import urllib.request

url = "http://127.0.0.1:8000/health"

for _ in range(30):
    try:
        with urllib.request.urlopen(url, timeout=2) as resp:
            if resp.status == 200:
                break
    except Exception:
        time.sleep(1)
else:
    raise SystemExit("Service did not become ready in time")
PY

python - <<'PY'
import urllib.request

with urllib.request.urlopen("http://127.0.0.1:8000/summary", timeout=5) as resp:
    if resp.status != 200:
        raise SystemExit("Summary endpoint did not return HTTP 200")
PY
