# Sentry MCP Server

## What This Tool Does

Retrieves Sentry issues, stack traces, releases, exception metadata, event fingerprints, and suspect commits for application errors.

## Why It Is Used in This Project

Allows the Copilot to turn a 500-error spike into a specific exception, file, function, release, and line number.

## Setup Steps

1. Create a Sentry service account or auth token with read-only access to the required organization and project.
2. Store the token in Vault, Kubernetes Secret, or a cloud secret manager.
3. Set `SENTRY_ORG` and `SENTRY_PROJECT` for the application.
4. Deploy `sentry-mcp` and register `sentry_get_issue`, `sentry_get_stacktrace`, and `sentry_get_release` in the MCP Gateway registry.
5. Keep Sentry tools read-only by default.

## Required Configuration

- `SENTRY_ORG`
- `SENTRY_PROJECT`
- `SENTRY_AUTH_TOKEN`

## Tools / Actions Exposed

- `sentry_get_issue`
- `sentry_get_stacktrace`
- `sentry_get_release`

## Validation Commands

```bash
curl http://localhost:8110/health
```
```bash
curl http://localhost:8110/tools
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
