# Sample Payment Service

This directory contains a small FastAPI payment service that can be deployed and monitored by the InfraPilot agent.

## Run locally

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
uvicorn payment.main:app --reload
```

The API exposes:

- `GET /health` (also available at `/healthcheck`) for deployment health verification.
- `POST /trigger-error` which randomly returns HTTP 500 and writes a simulated failure to stdout logs.

The simulated failure probability defaults to 50%. Set `TRIGGER_ERROR_PROBABILITY` between `0` and `1` to change it; use `1` to force a failure and `0` to disable failures.

## Build and run the container

```bash
docker build -t payment-service:local .
docker run --rm -p 8000:8000 payment-service:local
```

Then open `http://localhost:8000/health` or send a POST request to `http://localhost:8000/trigger-error`. The Docker image is ready to be tagged and pushed to ECR; the GitHub Actions deployment workflow will be added in a later step.

