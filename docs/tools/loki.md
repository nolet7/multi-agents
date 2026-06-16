# Loki MCP Server

## What This Tool Does

Searches logs, queries log ranges, retrieves labels, and summarizes repeated error patterns.

## Why It Is Used in This Project

Provides log evidence for root-cause analysis and validates whether errors stop after remediation.

## Setup Steps

1. Deploy Loki in the observability namespace.
2. Configure applications to send logs through Promtail, Fluent Bit, or another log forwarder.
3. Set `LOKI_URL` for the MCP server.
4. Register log query tools as read-only.
5. Apply query limits to avoid expensive log searches.

## Required Configuration

- `LOKI_URL`

## Tools / Actions Exposed

- `loki_search_logs`
- `loki_query_range`
- `loki_get_labels`

## Validation Commands

```bash
curl http://localhost:8117/health
```
```bash
curl $LOKI_URL/ready
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
