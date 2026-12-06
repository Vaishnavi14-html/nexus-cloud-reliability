import pytest
from nexus.engines.slo import evaluate_slo


def test_healthy_error_budget():
    result = evaluate_slo(100_000, 20, 99.9)
    assert result.status == "healthy"
    assert result.remaining_error_budget == 80
    assert result.availability_percent == 99.98


def test_exhausted_error_budget():
    assert evaluate_slo(10_000, 20, 99.9).status == "error_budget_exhausted"


def test_rejects_more_failures_than_requests():
    with pytest.raises(ValueError):
        evaluate_slo(10, 11, 99.9)
