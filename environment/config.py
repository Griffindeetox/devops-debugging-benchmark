import os
import yaml


def load_config() -> dict:
    config_path = os.getenv("DEPLOYMENT_CONFIG_PATH", "/app/deployment_config.yaml")

    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
