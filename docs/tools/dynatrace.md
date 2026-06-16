# Dynatrace MCP Server

## What This Tool Does

Reads Dynatrace problems, topology, entity health, traces, metrics, and dependency information.

## Why It Is Used in This Project

Helps identify impacted dependencies and probable root cause using topology-aware observability.

## Setup Steps

1. Create a Dynatrace API token with read-only scopes for problems, metrics, entities, and traces.
2. Set `DYNATRACE_ENV_URL` and store the API token securely.
3. Register Dynatrace problem, topology, and metric tools as read-only.
4. Use topology output to enrich RCA and blast-radius analysis.

## Required Configuration

- `DYNATRACE_ENV_URL`
- `DYNATRACE_API_TOKEN`

## Tools / Actions Exposed

- `dynatrace_get_problem`
- `dynatrace_get_topology`
- `dynatrace_get_metrics`

## Validation Commands

```bash
curl http://localhost:8119/health
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
