from fastapi import FastAPI
import os
import httpx

app = FastAPI(title="SRE Copilot Orchestrator", version="0.1.0")
MCP_GATEWAY_URL = os.getenv("MCP_GATEWAY_URL", "http://mcp-gateway:8090")

PRODUCTION_IMPACTING = {"argocd_rollback_app", "k8s_restart_deployment", "k8s_scale_deployment", "servicenow_close_incident"}

async def execute_tool(tool_name: str, arguments: dict, user: str) -> dict:
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            f"{MCP_GATEWAY_URL}/tools/execute",
            json={"tool_name": tool_name, "arguments": arguments, "user": user},
        )
        response.raise_for_status()
        return response.json()

@app.get("/health")
async def health():
    return {"status": "ok", "service": "orchestrator"}

@app.post("/workflow/triage")
async def triage(payload: dict):
    user = payload.get("user", "sre-user")
    service = payload.get("service", "checkout-api")
    evidence = []

    tool_calls = [
        ("sentry_get_stacktrace", {"service": service, "issue": "checkout-500-spike"}),
        ("github_get_file_at_line", {"repo": "checkout-api", "path": "src/checkout/payment.py", "line": 87, "ref": "main"}),
        ("k8s_get_pod_health", {"namespace": "checkout", "selector": "app=checkout-api"}),
        ("argocd_get_app_status", {"app_name": "checkout-api"}),
        ("prom_query_range", {"query": 'sum(rate(http_requests_total{service="checkout-api",status=~"5.."}[5m]))', "window": "30m"}),
        ("servicenow_update_work_notes", {"incident": "INC-CHKOUT-500-0001", "notes": "Copilot gathered initial incident evidence."}),
    ]

    for tool_name, args in tool_calls:
        result = await execute_tool(tool_name, args, user)
        evidence.append({"source": tool_name, "summary": result.get("summary"), "data": result.get("data")})

    recommended_action = {
        "action": "argocd_rollback_app",
        "risk_class": "production_impacting",
        "requires_approval": True,
        "reason": "500-error spike correlates with latest Argo CD revision and Sentry stack trace points to a recently changed payment path.",
    }

    return {
        "summary": (
            "Checkout API is experiencing a 500-error spike. Sentry identifies a failing payment authorization path. "
            "GitHub points to src/checkout/payment.py line 87. Kubernetes shows degraded readiness after the latest rollout. "
            "Argo CD reports the latest revision is synced but degraded. Recommended rollback requires approval."
        ),
        "evidence": evidence,
        "recommended_actions": [recommended_action],
        "approval_required": True,
        "rca_draft": {
            "impact": "Checkout transactions are failing for a subset of customers.",
            "root_cause_hypothesis": "Recent payment-path code change introduced a null handling failure.",
            "corrective_action": "Rollback affected revision or deploy a validated fix after approval.",
        },
    }
