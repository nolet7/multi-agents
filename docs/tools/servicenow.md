# ServiceNow MCP Server

## What This Tool Does

Creates and updates incidents, adds work notes, links change records, creates tasks, and prepares closure notes.

## Why It Is Used in This Project

Keeps ITSM records accurate without engineers manually copying evidence from monitoring tools into tickets.

## Setup Steps

1. Create a ServiceNow integration user with least-privilege access to incident, problem, and change tables.
2. Store credentials in Vault or Kubernetes Secret.
3. Set `SERVICENOW_INSTANCE` and credential references.
4. Register incident read and work-note update tools.
5. Require approval for incident closure and change closure.

## Required Configuration

- `SERVICENOW_INSTANCE`
- `SERVICENOW_USERNAME`
- `SERVICENOW_PASSWORD`

## Tools / Actions Exposed

- `servicenow_get_incident`
- `servicenow_update_work_notes`
- `servicenow_close_incident`

## Validation Commands

```bash
curl http://localhost:8114/health
```
```bash
curl http://localhost:8114/tools
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
