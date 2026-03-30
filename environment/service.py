import json
from config import load_config


def build_summary() -> dict:
    config = load_config()
    return {
        "environment": config["environment"],
        "version": config["version"],
        "replicas": config["replicas"],
        "owner": config["owner"],
    }


def write_summary_report(summary: dict) -> str:
    output_path = "/app/reports/deployment_report.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(summary, f)

    return output_path
