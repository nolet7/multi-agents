# Datadog MCP Server

## What This Tool Does

Reads monitors, metrics, logs, APM traces, SLOs, incidents, and service health data from Datadog.

## Why It Is Used in This Project

Adds enterprise APM and SLO context to the Copilot’s incident investigation workflow.

## Setup Steps

1. Create Datadog API and application keys with least-privilege read access.
2. Set `DATADOG_SITE` based on your Datadog region.
3. Store keys in Vault or Kubernetes Secret.
4. Register monitor, log, APM, and SLO tools as read-only.
5. Do not allow Datadog monitor mutation without approval.

## Required Configuration

- `DATADOG_SITE`
- `DATADOG_API_KEY`
- `DATADOG_APP_KEY`

## Tools / Actions Exposed

- `datadog_get_monitor`
- `datadog_search_logs`
- `datadog_get_slo`

## Validation Commands

```bash
curl http://localhost:8118/health
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
