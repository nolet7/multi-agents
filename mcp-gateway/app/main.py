from fastapi import FastAPI, HTTPException
from datetime import datetime, timezone
from pathlib import Path
import json
import yaml

app = FastAPI(title="MCP Gateway", version="0.1.0")

READ_ONLY_PREFIXES = ("prom_", "grafana_", "loki_", "datadog_", "dynatrace_", "sentry_", "github_get", "github_compare", "k8s_get", "argocd_get", "servicenow_get")
CONTROLLED_WRITE = {"servicenow_update_work_notes", "github_create_issue", "create_rca_draft"}
PRODUCTION_IMPACTING = {"k8s_restart_deployment", "k8s_scale_deployment", "argocd_rollback_app", "servicenow_close_incident"}

def classify_tool(tool_name: str) -> str:
    if tool_name in PRODUCTION_IMPACTING:
        return "production_impacting"
    if tool_name in CONTROLLED_WRITE:
        return "controlled_write"
    if tool_name.startswith(READ_ONLY_PREFIXES):
        return "read_only"
    return "unknown"

def redact(value):
    if isinstance(value, dict):
        return {
            k: ("***REDACTED***" if any(s in k.lower() for s in ["token", "secret", "password", "key"]) else redact(v))
            for k, v in value.items()
        }
    if isinstance(value, list):
        return [redact(v) for v in value]
    return value

def audit(event: dict):
    event["ts"] = datetime.now(timezone.utc).isoformat()
    path = Path("/tmp/mcp-gateway-audit.log")
    existing = path.read_text() if path.exists() else ""
    path.write_text(existing + json.dumps(redact(event)) + "\n")

def load_registry():
    path = Path("/app/registry.yaml")
    if not path.exists():
        path = Path("registry.yaml")
    return yaml.safe_load(path.read_text())

@app.get("/health")
async def health():
    return {"status": "ok", "service": "mcp-gateway"}

@app.get("/ready")
async def ready():
    return {"status": "ready", "service": "mcp-gateway"}

@app.get("/tools")
async def list_tools():
    return load_registry()

@app.post("/tools/execute")
async def execute_tool(request: dict):
    tool_name = request.get("tool_name")
    arguments = request.get("arguments", {})
    user = request.get("user", "unknown")

    if not tool_name:
        raise HTTPException(status_code=400, detail="tool_name is required")

    risk_class = classify_tool(tool_name)
    if risk_class == "unknown":
        audit({"event": "tool_denied", "user": user, "tool": tool_name, "reason": "unknown_tool"})
        raise HTTPException(status_code=403, detail=f"Tool not authorized: {tool_name}")

    if risk_class == "production_impacting" and not arguments.get("approval_id"):
        audit({"event": "approval_required", "user": user, "tool": tool_name, "risk_class": risk_class})
        return {
            "status": "blocked",
            "approval_required": True,
            "risk_class": risk_class,
            "summary": "Approval is required before this production-impacting action can execute.",
        }

    result = {
        "status": "ok",
        "tool_name": tool_name,
        "risk_class": risk_class,
        "summary": f"{tool_name} executed through governed MCP Gateway.",
        "data": sample_data(tool_name, arguments),
    }
    audit({"event": "tool_executed", "user": user, "tool": tool_name, "risk_class": risk_class, "arguments": arguments, "result": result})
    return result

def sample_data(tool_name: str, arguments: dict):
    if tool_name == "sentry_get_stacktrace":
        return {
            "issue_id": "SENTRY-CHKOUT-500-1042",
            "exception": "AttributeError: 'NoneType' object has no attribute 'tokenize'",
            "file": "src/checkout/payment.py",
            "line": 87,
            "function": "authorize_payment",
            "release": "checkout-api@2026.06.15-abc123",
            "fingerprint": "checkout-payment-null-token",
        }
    if tool_name == "github_get_file_at_line":
        return {
            "repo": arguments.get("repo"),
            "path": arguments.get("path"),
            "line": arguments.get("line"),
            "code": "token = payment_method.tokenize()",
            "blame": "commit abc123, PR #482, author platform-payments",
        }
    if tool_name == "k8s_get_pod_health":
        return {"status": "degraded", "ready": "3/8", "restarts": 11, "readiness_failures": 6}
    if tool_name == "argocd_get_app_status":
        return {"app": arguments.get("app_name"), "sync": "Synced", "health": "Degraded", "revision": "abc123"}
    if tool_name == "prom_query_range":
        return {"error_rate": "12.8%", "latency_p95": "1.9s", "window": arguments.get("window")}
    if tool_name == "servicenow_update_work_notes":
        return {"incident": arguments.get("incident"), "updated": True}
    return {"arguments": arguments}
