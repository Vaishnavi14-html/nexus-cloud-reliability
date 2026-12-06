from fastapi import FastAPI

from nexus.engines.cost import analyze_costs
from nexus.engines.recommendations import generate_cost_recommendations
from nexus.engines.slo import evaluate_slo
from nexus.models import CostAnalysisRequest, SLORequest

app = FastAPI(
    title="NEXUS Cloud Reliability API",
    version="0.1.0",
    description="Local-first FinOps analysis and SLO evaluation. No cloud resources are modified.",
)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "nexus-api"}


@app.post("/v1/cost/analyze", tags=["finops"])
def cost_analysis(request: CostAnalysisRequest) -> dict:
    summary = analyze_costs(request.records, request.monthly_budget,
                            request.days_elapsed, request.days_in_month)
    return {
        "summary": {
            "actual_spend": summary.actual_spend,
            "forecast_month_end": summary.forecast_month_end,
            "monthly_budget": summary.monthly_budget,
            "budget_utilization_percent": summary.budget_utilization_percent,
            "forecast_variance": summary.forecast_variance,
            "status": summary.status,
            "service_breakdown": summary.service_breakdown,
        },
        "recommendations": generate_cost_recommendations(summary),
        "forecast_method": "linear_run_rate",
        "currency": "input_currency",
    }


@app.post("/v1/slo/evaluate", tags=["reliability"])
def slo_evaluation(request: SLORequest) -> dict:
    result = evaluate_slo(request.total_requests, request.failed_requests,
                          request.target_availability_percent)
    return {
        "availability_percent": result.availability_percent,
        "target_availability_percent": result.target_availability_percent,
        "allowed_failures": result.allowed_failures,
        "observed_failures": result.observed_failures,
        "remaining_error_budget": result.remaining_error_budget,
        "error_budget_consumed_percent": result.error_budget_consumed_percent,
        "status": result.status,
    }
