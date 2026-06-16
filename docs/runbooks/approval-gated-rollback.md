# Runbook: Approval-Gated Rollback

## Preconditions

- Incident impact is confirmed.
- Failed revision is identified.
- Previous healthy revision is known.
- Service owner or SRE lead approval is captured.

## Steps

1. Request approval.
2. Execute rollback through Argo CD.
3. Validate pod health.
4. Validate 500-error recovery.
5. Update ServiceNow.
6. Generate RCA draft.
