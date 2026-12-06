from dataclasses import dataclass


@dataclass(frozen=True)
class SLOEvaluation:
    availability_percent: float
    target_availability_percent: float
    allowed_failures: float
    observed_failures: int
    remaining_error_budget: float
    error_budget_consumed_percent: float
    status: str


def evaluate_slo(total_requests: int, failed_requests: int,
                 target_availability_percent: float) -> SLOEvaluation:
    """Evaluate a request-based availability SLO and its error budget."""
    if total_requests <= 0:
        raise ValueError("total_requests must be greater than zero")
    if not 0 <= failed_requests <= total_requests:
        raise ValueError("failed_requests must be between zero and total_requests")
    if not 0 < target_availability_percent <= 100:
        raise ValueError("target_availability_percent must be in (0, 100]")

    availability = (total_requests - failed_requests) / total_requests * 100
    allowed = total_requests * (1 - target_availability_percent / 100)
    remaining = allowed - failed_requests
    consumed = (failed_requests / allowed * 100) if allowed else (
        0.0 if failed_requests == 0 else 100.0
    )
    status = ("error_budget_exhausted" if remaining < 0 else
              "error_budget_low" if consumed >= 80 else "healthy")

    return SLOEvaluation(
        availability_percent=round(availability, 4),
        target_availability_percent=target_availability_percent,
        allowed_failures=round(allowed, 2),
        observed_failures=failed_requests,
        remaining_error_budget=round(remaining, 2),
        error_budget_consumed_percent=round(min(consumed, 100.0), 2),
        status=status,
    )
