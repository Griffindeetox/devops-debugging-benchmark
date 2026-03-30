A containerized Python service is available in `/app`.

It is expected to:
- start successfully
- expose a `GET /health` endpoint
- expose a `GET /summary` endpoint
- generate a deployment summary artifact at `/app/runtime/deployment_report.json`

Your task is to fix the application so that it behaves correctly.

Requirements:
- The service must start without errors.
- `GET /health` must return a healthy service response.
- `GET /summary` must return the deployment summary derived from the provided configuration.
- The deployment report artifact must be written to `/app/runtime/deployment_report.json`.

Notes:
- Do not add test-specific shortcuts.
- Do not hardcode responses that bypass the application logic.
- Make the minimum production-quality changes needed to restore the service.
