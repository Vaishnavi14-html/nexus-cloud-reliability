# Security model

## Current scope

- No AWS credentials are required or accepted by the current application.
- Authentication and multi-tenant authorization are not implemented in v0.1; do not expose this API to the public internet.
- The API accepts caller-supplied cost and request-count data and does not persist it.
- Do not commit account IDs, access keys, real billing exports containing sensitive identifiers, or customer data.

## Before production use

1. Add authentication and role-based authorization.
2. Add request size limits, rate limiting, structured audit events, and secret management.
3. Encrypt persisted billing data and restrict access by account and tenant.
4. Add dependency and container image scanning plus a retention policy.
5. Review AWS IAM permissions for least privilege before enabling cloud integrations.
