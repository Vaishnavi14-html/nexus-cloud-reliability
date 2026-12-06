from datetime import date
from pydantic import BaseModel, Field, field_validator


class CostRecord(BaseModel):
    usage_date: date
    service: str = Field(min_length=1, max_length=120)
    amount: float = Field(ge=0)

    @field_validator("service")
    @classmethod
    def normalize_service(cls, value: str) -> str:
        return value.strip()


class CostAnalysisRequest(BaseModel):
    records: list[CostRecord] = Field(min_length=1)
    monthly_budget: float = Field(gt=0)
    days_in_month: int = Field(ge=1)
    days_elapsed: int = Field(ge=1)

    @field_validator("days_elapsed")
    @classmethod
    def elapsed_not_over_month(cls, value: int, info):
        month_days = info.data.get("days_in_month")
        if month_days is not None and value > month_days:
            raise ValueError("days_elapsed cannot exceed days_in_month")
        return value


class SLORequest(BaseModel):
    total_requests: int = Field(gt=0)
    failed_requests: int = Field(ge=0)
    target_availability_percent: float = Field(gt=0, le=100)

    @field_validator("failed_requests")
    @classmethod
    def failures_not_over_total(cls, value: int, info):
        total = info.data.get("total_requests")
        if total is not None and value > total:
            raise ValueError("failed_requests cannot exceed total_requests")
        return value
