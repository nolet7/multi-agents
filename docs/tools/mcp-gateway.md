# MCP Gateway

## What This Tool Does

Central policy enforcement point for all AI-to-tool execution. It receives tool requests from agents, validates RBAC, classifies risk, applies approval rules, audits the request, and dispatches approved calls to domain MCP servers.

## Why It Is Used in This Project

Prevents the AI agent from directly accessing production systems or inventing unsafe actions.

## Setup Steps

1. Deploy the `mcp-gateway` service through Helm, Kustomize, or Docker Compose.
2. Mount `mcp-gateway/registry.yaml` as the approved tool registry.
3. Mount `mcp-gateway/policies/rbac.yaml` as the role and approval policy.
4. Set `MCP_AUDIT_ENABLED=true` and configure persistent audit storage for production.
5. Connect the orchestrator to the gateway using `MCP_GATEWAY_URL`.

## Required Configuration

- `MCP_GATEWAY_URL`
- `RBAC_POLICY_PATH`
- `MCP_TOOL_REGISTRY_PATH`
- `MCP_AUDIT_ENABLED`

## Tools / Actions Exposed

- `tool registry`
- `RBAC enforcement`
- `audit logger`
- `approval gate`
- `risk classifier`

## Validation Commands

```bash
curl http://localhost:8090/health
```
```bash
curl http://localhost:8090/tools
```
```bash
curl -X POST http://localhost:8090/tools/execute -H 'Content-Type: application/json' -d '{"tool_name":"sentry_get_stacktrace","arguments":{"service":"checkout-api"},"user":"sre-user"}'
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
