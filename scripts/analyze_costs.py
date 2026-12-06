import argparse
import csv
import json
from datetime import date
from pathlib import Path

from nexus.engines.cost import analyze_costs
from nexus.engines.recommendations import generate_cost_recommendations
from nexus.models import CostRecord


def load_records(path: Path) -> list[CostRecord]:
    with path.open(newline="", encoding="utf-8") as handle:
        return [
            CostRecord(usage_date=date.fromisoformat(row["usage_date"]),
                       service=row["service"], amount=float(row["amount"]))
            for row in csv.DictReader(handle)
        ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze period-to-date cloud costs.")
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--budget", type=float, required=True)
    parser.add_argument("--days-elapsed", type=int, default=15)
    parser.add_argument("--days-in-month", type=int, default=30)
    args = parser.parse_args()
    summary = analyze_costs(load_records(args.csv_file), args.budget,
                            args.days_elapsed, args.days_in_month)
    print(json.dumps({
        "summary": summary.__dict__,
        "recommendations": generate_cost_recommendations(summary),
        "forecast_method": "linear_run_rate",
        "note": "Synthetic/local analysis; not an AWS Cost Explorer forecast.",
    }, indent=2))


if __name__ == "__main__":
    main()
