# Architecture — v0.1

NEXUS is local-first and has three layers:

1. **API:** FastAPI health, cost-analysis, and SLO endpoints.
2. **Domain engines:** deterministic cost aggregation, linear run-rate forecast, SLO availability/error-budget calculations, and explainable investigation prompts.
3. **Inputs:** caller-supplied JSON or a synthetic CSV sample. No AWS account connection is required.

```mermaid
flowchart TD
    A[CSV or JSON input] --> B[FastAPI or CLI]
    B --> C[Cost analysis engine]
    B --> D[SLO evaluation engine]
    C --> E[Cost recommendations]
    E --> F[JSON report]
    D --> F
```

## Design decisions

- Domain calculations are separate from HTTP handlers and are unit-tested.
- Forecasting is a transparent linear run-rate baseline, not an ML model or AWS Cost Explorer result.
- Recommendations are investigation prompts only; they never resize, stop, or modify infrastructure.
- Sample data is synthetic and uses an unspecified input currency.

## Roadmap

- AWS Cost and Usage Report ingestion with schema validation and account/region dimensions.
- CloudWatch metrics, SLO windows, burn-rate alerts, and incident timelines.
- Opt-in Terraform examples with cost estimates and teardown runbooks.
- Historical persistence, multi-account isolation, and audit events.
