# GitHub MCP Server

## What This Tool Does

Reads repository files, blame data, commits, pull requests, workflow history, and commit comparisons.

## Why It Is Used in This Project

Maps runtime errors from Sentry to the exact source file, line of code, commit, and owner.

## Setup Steps

1. Create a GitHub App or fine-grained token with read-only repository access.
2. Grant access only to the repositories required by the SRE Copilot.
3. Store credentials in Vault or Kubernetes Secret.
4. Set `GITHUB_ORG`, `GITHUB_REPO`, and `GITHUB_DEFAULT_BRANCH`.
5. Register read-only GitHub tools in the MCP Gateway registry.
6. Require approval for write actions such as creating PRs or changing repository content.

## Required Configuration

- `GITHUB_ORG`
- `GITHUB_REPO`
- `GITHUB_DEFAULT_BRANCH`
- `GITHUB_TOKEN`

## Tools / Actions Exposed

- `github_get_file_at_line`
- `github_get_blame`
- `github_compare_commits`
- `github_get_recent_commits`

## Validation Commands

```bash
curl http://localhost:8111/health
```
```bash
curl http://localhost:8111/tools
```

## Production Notes

- Use least-privilege access for all credentials.
- Store tokens in Vault, KMS, External Secrets, or Kubernetes Secrets managed by your security process.
- Route all AI access through the MCP Gateway. Do not allow direct model-to-tool access.
- Keep read-only tools separate from write-capable tools.
- Require approval for production-impacting actions.
- Ensure all tool calls are audited.
