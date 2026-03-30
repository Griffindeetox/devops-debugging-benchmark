from pathlib import Path


APP_DIR = Path("/app")


def write_file(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def fix_start_script() -> None:
    content = """#!/usr/bin/env bash
set -euo pipefail

export DEPLOYMENT_CONFIG_PATH=/app/deployment_config.yaml

uvicorn main:app --host 0.0.0.0 --port 8000
"""
    write_file(APP_DIR / "start.sh", content)


def fix_service_file() -> None:
    content = """import json
from pathlib import Path

from config import load_config


def build_summary() -> dict:
    config = load_config()
    return {
        "environment": config["environment"],
        "version": config["version"],
        "replicas": int(config["replicas"]),
        "owner": config["owner"],
    }


def write_summary_report(summary: dict) -> str:
    runtime_dir = Path("/app/runtime")
    runtime_dir.mkdir(parents=True, exist_ok=True)

    output_path = runtime_dir / "deployment_report.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f)

    return str(output_path)
"""
    write_file(APP_DIR / "service.py", content)


def main() -> None:
    fix_start_script()
    fix_service_file()


if __name__ == "__main__":
    main()
