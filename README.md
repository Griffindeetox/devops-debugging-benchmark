# DevOps Debugging Benchmark: Containerized Service Recovery

## Overview

This project simulates a broken containerized Python service and focuses on the kind of multi-step debugging often required in real DevOps and backend support work.

The service is intentionally affected by several realistic issues across startup, configuration handling, runtime artifact generation, and data normalization. The goal is to restore the application so it starts correctly, exposes working API endpoints, and generates the expected output file.

This project was built as a practical exercise in production-style troubleshooting, reproducibility, and functional validation.

## Scenario

A containerized Python API is expected to:

- start successfully
- expose a health endpoint
- expose a summary endpoint
- generate a deployment summary artifact during runtime

However, the service is broken due to multiple issues, including:

- incorrect startup command behavior
- environment variable mismatch
- incorrect runtime output path
- inconsistent data type handling from configuration input

The task is to diagnose and fix the service in a controlled, reproducible environment.

## What This Project Demonstrates

- debugging containerized services
- tracing runtime failures from logs and code behavior
- fixing configuration and environment-related issues
- handling filesystem and output artifact problems
- writing functional tests for behavior verification
- designing realistic DevOps troubleshooting scenarios

## Tech Stack

- Python 3.12
- FastAPI
- Docker
- Pytest
- YAML configuration

## Project Structure

```text
restore_broken_python_service/
├── task.toml
├── instruction.md
├── environment/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py
│   ├── config.py
│   ├── service.py
│   ├── deployment_config.yaml
│   └── start.sh
├── solution/
│   ├── solve.sh
│   └── fix_task.py
└── tests/
    ├── test.sh
    └── test_outputs.py
