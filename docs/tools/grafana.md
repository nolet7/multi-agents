# Grafana MCP Server

## What This Tool Does

Searches dashboards, retrieves dashboard links, reads alert panels, and returns visualization context for services.

## Why It Is Used in This Project

Helps the Copilot point engineers to the right dashboard and summarize operational views during incidents.

## Setup Steps

1. Create a Grafana service account with viewer permissions.
2. Store the service account token as a secret.
3. Set `GRAFANA_URL` and token reference.
4. Register dashboard search and alert lookup tools as read-only.

## Required Configuration

- `GRAFANA_URL`
- `GRAFANA_TOKEN`

## Tools / Actions Exposed

- `grafana_search_dashboard`
- `grafana_get_dashboard`
- `grafana_get_alerts`

## Validation Commands

```bash
curl http://localhost:8116/health
```
```bash
curl $GRAFANA_URL/api/health
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
