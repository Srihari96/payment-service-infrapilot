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

Then open `http://localhost:8000/health` or send a POST request to `http://localhost:8000/trigger-error`.

## GitHub Actions deployment

The workflow in `.github/workflows/build-push-ecr.yml` builds and pushes `latest` and a unique commit-tagged image on each push to `main`. Once ECS is configured, it registers a new revision from `task-definition.json` using that commit-tagged image, then updates the service and waits for it to stabilize. The task definition checks `/health` inside the container and sends stdout/stderr to CloudWatch Logs.

Configure these repository variables under **Settings → Secrets and variables → Actions → Variables**:

- `AWS_REGION`
- `ECR_REPOSITORY` (for example, `infrapilot/payment-api`)
- `ECS_DEPLOY_ENABLED` (`true` only after the ECS service and deployment permissions are ready)
- `ECS_CLUSTER`
- `ECS_SERVICE`
- `ECS_TASK_EXECUTION_ROLE_ARN`

Before enabling deployment, create the `/ecs/payment-api` CloudWatch log group and make sure the task execution role can pull from ECR and write to CloudWatch Logs. Keep `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` as Actions secrets. The deploy job stays skipped until `ECS_DEPLOY_ENABLED` is set to `true`, so image builds can run while the ECS service is being configured.

Use **Actions → Stop payment service → Run workflow** to scale the ECS service to zero after testing. The workflow waits for its tasks to stop. ECR images and CloudWatch logs remain stored; this only stops the running service tasks.

