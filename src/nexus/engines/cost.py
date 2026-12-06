from collections import defaultdict
from dataclasses import dataclass
from typing import Iterable

from nexus.models import CostRecord


@dataclass(frozen=True)
class CostSummary:
    actual_spend: float
    forecast_month_end: float
    monthly_budget: float
    budget_utilization_percent: float
    forecast_variance: float
    status: str
    service_breakdown: dict[str, float]


def analyze_costs(records: Iterable[CostRecord], monthly_budget: float,
                  days_elapsed: int, days_in_month: int) -> CostSummary:
    """Calculate a transparent linear run-rate from period-to-date cost records.

    Records must represent one billing period and one currency. This is not an
    AWS Cost Explorer forecast and makes no prediction about future workload.
    """
    if monthly_budget <= 0:
        raise ValueError("monthly_budget must be greater than zero")
    if not 1 <= days_elapsed <= days_in_month:
        raise ValueError("days_elapsed must be between 1 and days_in_month")

    by_service: dict[str, float] = defaultdict(float)
    actual = 0.0
    for record in records:
        amount = float(record.amount)
        actual += amount
        by_service[record.service] += amount

    forecast = actual / days_elapsed * days_in_month
    utilization = actual / monthly_budget * 100
    variance = forecast - monthly_budget
    status = ("projected_over_budget" if forecast > monthly_budget else
              "at_risk" if forecast >= monthly_budget * 0.9 else "on_track")

    return CostSummary(
        actual_spend=round(actual, 2),
        forecast_month_end=round(forecast, 2),
        monthly_budget=round(monthly_budget, 2),
        budget_utilization_percent=round(utilization, 2),
        forecast_variance=round(variance, 2),
        status=status,
        service_breakdown={k: round(v, 2) for k, v in
                           sorted(by_service.items(), key=lambda item: item[1], reverse=True)},
    )
