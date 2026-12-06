from nexus.engines.cost import CostSummary


def generate_cost_recommendations(summary: CostSummary) -> list[dict[str, str]]:
    """Generate explainable investigation prompts; never changes cloud resources."""
    items: list[dict[str, str]] = []
    if summary.status == "projected_over_budget":
        items.append({
            "priority": "high", "category": "budget",
            "recommendation": "Review the month-end forecast and identify avoidable spend before changing capacity.",
            "evidence": f"Run-rate forecast is {summary.forecast_month_end:.2f}, {abs(summary.forecast_variance):.2f} above budget.",
        })
    elif summary.status == "at_risk":
        items.append({
            "priority": "medium", "category": "budget",
            "recommendation": "Inspect the largest cost drivers and validate the remaining month's workload assumptions.",
            "evidence": f"Forecast is within 10% of the monthly budget ({summary.forecast_month_end:.2f}).",
        })

    if summary.service_breakdown and summary.actual_spend:
        service, amount = next(iter(summary.service_breakdown.items()))
        share = amount / summary.actual_spend * 100
        if share >= 50:
            items.append({
                "priority": "medium", "category": "cost_concentration",
                "recommendation": f"Break down {service} usage by resource, region, and usage type.",
                "evidence": f"{service} accounts for {share:.1f}% of period-to-date spend.",
            })
    if not items:
        items.append({
            "priority": "low", "category": "review",
            "recommendation": "Continue monitoring daily spend and compare actual usage with the forecast.",
            "evidence": "No threshold-based cost risk was detected from the supplied records.",
        })
    return items
