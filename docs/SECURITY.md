# Security

- PII minimization: redact inputs at ingress (see `common.utils`).
- Prompt injection hardening: restrict unsafe tools; sanitize external calls.
- Audit trails via immutable event log (stub in `metrics.trackers`).
