# Prometheus MCP Server

## What This Tool Does

Queries metrics, alert rules, targets, service health, request rates, error rates, latency, and SLO burn-rate signals.

## Why It Is Used in This Project

Provides quantitative evidence for incident impact, recovery validation, and SLO reporting.

## Setup Steps

1. Deploy Prometheus in the observability namespace.
2. Expose Prometheus internally through a ClusterIP service.
3. Set `PROMETHEUS_URL` to the internal service URL.
4. Register read-only Prometheus query tools.
5. Use recording rules for common SLO and error-budget queries.

## Required Configuration

- `PROMETHEUS_URL`

## Tools / Actions Exposed

- `prom_query`
- `prom_query_range`
- `prom_get_alerts`

## Validation Commands

```bash
curl http://localhost:8115/health
```
```bash
curl $PROMETHEUS_URL/-/ready
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
