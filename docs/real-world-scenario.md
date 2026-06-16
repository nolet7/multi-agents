# Real-World Enterprise Scenario

## Context

A production checkout platform serves customer transactions. The service is deployed through Argo CD and monitored with Prometheus, Grafana, Loki, Datadog, Dynatrace, and Sentry. Incidents are managed in ServiceNow.

## Incident

A new checkout-api release causes a spike in HTTP 500 errors. Sentry reports a stack trace in the payment authorization path. Kubernetes shows degraded readiness after rollout. Argo CD reports the latest revision is synced but unhealthy.

## Copilot Outcome

The SRE Copilot correlates the Sentry stack trace with a GitHub line of code, checks deployment state, updates ServiceNow, and recommends rollback. The rollback is blocked until an approved SRE lead authorizes it.
