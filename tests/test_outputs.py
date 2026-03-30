import json
import subprocess
import time
import urllib.request
from pathlib import Path


BASE_URL = "http://127.0.0.1:8000"


def wait_for_service(url: str, timeout: int = 30) -> None:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2) as resp:
                if resp.status == 200:
                    return
        except Exception:
            time.sleep(1)
    raise RuntimeError(f"Service at {url} did not become ready in time")


def fetch_json(url: str) -> dict:
    with urllib.request.urlopen(url, timeout=5) as resp:
        assert resp.status == 200
        return json.loads(resp.read().decode("utf-8"))


def expected_summary() -> dict:
    return {
        "environment": "staging",
        "version": "2026.03.1",
        "replicas": 3,
        "owner": "platform-team",
    }


def test_health_endpoint_returns_expected_payload():
    proc = subprocess.Popen(
        ["bash", "/app/start.sh"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    try:
        wait_for_service(f"{BASE_URL}/health")
        health = fetch_json(f"{BASE_URL}/health")

        assert health == {
            "status": "ok",
            "service": "deployment-summary-api",
        }
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def test_summary_endpoint_returns_expected_schema_and_values():
    proc = subprocess.Popen(
        ["bash", "/app/start.sh"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    try:
        wait_for_service(f"{BASE_URL}/health")
        summary = fetch_json(f"{BASE_URL}/summary")

        assert summary["environment"] == "staging"
        assert summary["version"] == "2026.03.1"
        assert int(summary["replicas"]) == 3
        assert summary["owner"] == "platform-team"

        assert set(summary.keys()) == {"environment", "version", "replicas", "owner"}
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def test_summary_report_file_exists_in_runtime_directory():
    proc = subprocess.Popen(
        ["bash", "/app/start.sh"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    try:
        wait_for_service(f"{BASE_URL}/health")
        summary = fetch_json(f"{BASE_URL}/summary")

        report_path = Path("/app/runtime/deployment_report.json")
        assert report_path.exists(), "deployment report file was not created in /app/runtime"

        report = json.loads(report_path.read_text(encoding="utf-8"))
        assert report == expected_summary()
        assert report == summary
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


def test_report_is_not_written_to_legacy_reports_directory():
    proc = subprocess.Popen(
        ["bash", "/app/start.sh"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    try:
        wait_for_service(f"{BASE_URL}/health")
        fetch_json(f"{BASE_URL}/summary")

        legacy_path = Path("/app/reports/deployment_report.json")
        assert not legacy_path.exists(), "legacy report path should not be used"
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
