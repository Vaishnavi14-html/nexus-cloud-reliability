from fastapi.testclient import TestClient
from nexus.api import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_cost_analysis_endpoint():
    response = client.post("/v1/cost/analyze", json={
        "records": [
            {"usage_date": "2026-12-01", "service": "EC2", "amount": 60},
            {"usage_date": "2026-12-02", "service": "S3", "amount": 40},
        ],
        "monthly_budget": 250,
        "days_elapsed": 10,
        "days_in_month": 30,
    })
    assert response.status_code == 200
    assert response.json()["summary"]["status"] == "projected_over_budget"
    assert response.json()["forecast_method"] == "linear_run_rate"


def test_slo_endpoint_validation():
    response = client.post("/v1/slo/evaluate", json={
        "total_requests": 1000, "failed_requests": 5,
        "target_availability_percent": 99.9,
    })
    assert response.status_code == 200
    assert response.json()["status"] == "error_budget_exhausted"
