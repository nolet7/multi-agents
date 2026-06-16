# Runbook: Checkout 500 Errors with Sentry and GitHub

1. Confirm 500-error spike from Prometheus or Datadog.
2. Pull Sentry issue and stack trace.
3. Identify top application frame.
4. Map file and line to GitHub.
5. Check blame and recent PRs.
6. Check Argo CD revision.
7. Check Kubernetes workload health.
8. Update ServiceNow work notes.
9. Recommend rollback only when evidence supports change correlation.
10. Require approval for rollback.
