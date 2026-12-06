from datetime import date
import pytest

from nexus.engines.cost import analyze_costs
from nexus.models import CostRecord


def sample_records():
    return [
        CostRecord(usage_date=date(2026, 12, 1), service="EC2", amount=60),
        CostRecord(usage_date=date(2026, 12, 2), service="S3", amount=40),
    ]


def test_forecast_and_service_breakdown():
    result = analyze_costs(sample_records(), 250, 10, 30)
    assert result.actual_spend == 100
    assert result.forecast_month_end == 300
    assert result.status == "projected_over_budget"
    assert result.service_breakdown == {"EC2": 60, "S3": 40}


def test_at_risk_threshold():
    assert analyze_costs(sample_records(), 300, 10, 30).status == "at_risk"


def test_rejects_invalid_period():
    with pytest.raises(ValueError):
        analyze_costs(sample_records(), 100, 31, 30)
