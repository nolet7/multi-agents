# Azure Security Design

## Identity

- Microsoft Entra ID provides user SSO.
- AKS Workload Identity allows pods to access Azure resources without storing credentials in code.
- GitHub Actions uses OIDC federation to deploy without long-lived Azure service principal secrets.
- Managed identities are used wherever possible.

## Secrets

- Azure Key Vault stores tokens and credentials.
- Secrets Store CSI Driver mounts secrets into pods when required.
- Sensitive values are never stored in Git.
- MCP Gateway redacts secrets from audit logs and responses.

## Network

- AKS runs inside a dedicated VNet.
- Private endpoints are used for Key Vault, ACR, Azure OpenAI, AI Search, PostgreSQL, Redis, and Storage where possible.
- Application Gateway WAF provides public ingress.
- Azure Firewall or NAT Gateway controls egress.
- Network Policies restrict pod-to-pod traffic.

## AI Safety

- MCP Gateway allow-lists tools.
- Production-impacting actions require approval.
- Prompt injection controls treat logs, stack traces, tickets, and runbooks as untrusted input.
- Output validation blocks unsupported claims and secrets.
- Audit logging records prompts, tool calls, approvals, denials, and results.

## Kubernetes Security

- Separate namespaces for prod, stage, dev, observability, and GitOps.
- Pod security standards enforced.
- Resource limits configured.
- Readiness and liveness probes configured.
- ServiceAccounts scoped by least privilege.
- No direct shell execution tools are registered.
