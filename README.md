# NEXUS — Cloud Reliability & FinOps Engineering Platform

NEXUS is a local-first engineering platform for cloud cost visibility and service reliability. The v0.1 foundation provides a tested API and CLI for period-to-date cost analysis, transparent month-end run-rate forecasting, service-level objective (SLO) evaluation, error-budget tracking, and explainable investigation prompts.

> **Status: v0.1 foundation.** This version runs locally and in Docker. AWS Cost Explorer, CUR ingestion, CloudWatch integration, Terraform deployment, authentication, and production persistence are planned—not implemented. The current application creates no AWS resources.

## Why this project

Cloud engineering includes more than provisioning infrastructure. Teams need to understand spend, quantify reliability, identify budget risk, and turn operational signals into useful investigations. NEXUS is being built around those workflows.

## Implemented

- FastAPI endpoints for health, cost analysis, and SLO evaluation
- Deterministic cost aggregation by service
- Linear month-end run-rate forecast and budget status thresholds
- Request-based availability SLO and error-budget evaluation
- Explainable cost investigation recommendations
- CSV analysis CLI and synthetic sample data
- Unit/API tests and GitHub Actions CI
- Docker image and Compose configuration
- Architecture, security, and local runbook documentation

## Technology

Python 3.11+, FastAPI, Pydantic, pytest, Docker, GitHub Actions.

## Quick start

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn nexus.api:app --app-dir src --reload
```

- API health: http://127.0.0.1:8000/health
- Interactive API docs: http://127.0.0.1:8000/docs
- Run tests: `python -m pytest`

## Example request

POST `/v1/cost/analyze`:

```json
{
  "records": [
    {"usage_date": "2026-12-01", "service": "Amazon EC2", "amount": 42.5},
    {"usage_date": "2026-12-02", "service": "Amazon S3", "amount": 6.1}
  ],
  "monthly_budget": 500,
  "days_elapsed": 15,
  "days_in_month": 30
}
```

The response includes actual spend, forecast, budget utilization, service breakdown, status, and recommendations. All records must represent the same billing period and currency. The forecast is a simple linear run-rate calculation; it is not an AWS billing prediction.

## Repository structure

```text
src/nexus/       API, request models, cost and SLO engines
scripts/         CSV analysis CLI
data/            Synthetic sample cost records
tests/           Domain and API tests
docs/            Architecture, security, and runbooks
.github/         Continuous integration workflow
```

## Engineering principles

- **Cost-aware by default:** local execution first; no surprise cloud resources.
- **Explainable outputs:** calculations and thresholds are documented.
- **Safe automation:** v0.1 recommends investigations; it does not change infrastructure.
- **Evidence over claims:** roadmap items are not described as completed.

## Roadmap

1. **Foundation (current):** cost/SLO domain engines, API, CLI, tests, CI, Docker.
2. **Cloud data integration:** validated AWS CUR ingestion and optional Cost Explorer adapter.
3. **Observability:** CloudWatch metric ingestion, SLO windows, alert evaluation, and incident timelines.
4. **Infrastructure as code:** opt-in Terraform examples, least-privilege IAM, deployment and teardown runbooks.
5. **Operational maturity:** authentication, persistence, audit trail, dashboards, security scans, and load testing.

See [architecture](docs/architecture.md), [security model](docs/security.md), and [local runbook](docs/runbooks/local-development.md).
