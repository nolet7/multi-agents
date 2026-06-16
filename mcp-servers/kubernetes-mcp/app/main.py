from fastapi import FastAPI

TOOLS = ['k8s_get_pod_health', 'k8s_get_events', 'k8s_get_logs']
app = FastAPI(title="Kubernetes MCP Server", version="0.1.0")

@app.get("/health")
async def health():
    return {"status": "ok", "service": "kubernetes-mcp"}

@app.get("/ready")
async def ready():
    return {"status": "ready", "service": "kubernetes-mcp"}

@app.get("/tools")
async def list_tools():
    return {"tools": TOOLS}

@app.post("/execute")
async def execute(request: dict):
    tool_name = request.get("tool_name")
    arguments = request.get("arguments", {})
    if tool_name not in TOOLS:
        return {"status": "error", "message": f"Unsupported tool: {tool_name}"}
    return {
        "status": "ok",
        "tool_name": tool_name,
        "summary": f"Kubernetes MCP Server handled {tool_name}",
        "data": {"arguments": arguments},
    }
