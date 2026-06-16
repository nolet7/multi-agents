from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
import os
import httpx

app = FastAPI(title="SRE Copilot API Gateway", version="0.1.0")
ORCHESTRATOR_URL = os.getenv("ORCHESTRATOR_URL", "http://orchestrator:8095")

class CopilotRequest(BaseModel):
    message: str = Field(..., min_length=1)
    service: str = "checkout-api"
    incident_id: str | None = None

@app.get("/health")
async def health():
    return {"status": "ok", "service": "api-gateway"}

@app.get("/ready")
async def ready():
    return {"status": "ready", "service": "api-gateway"}

@app.post("/copilot/ask")
async def ask_copilot(request: CopilotRequest, x_user: str | None = Header(default="sre-user")):
    if not x_user:
        raise HTTPException(status_code=401, detail="Missing user context")
    async with httpx.AsyncClient(timeout=45) as client:
        response = await client.post(
            f"{ORCHESTRATOR_URL}/workflow/triage",
            json={**request.model_dump(), "user": x_user},
        )
        response.raise_for_status()
        return response.json()

@app.post("/incidents")
async def create_incident(payload: dict, x_user: str | None = Header(default="sre-user")):
    return {
        "incident_id": "INC-CHKOUT-500-0001",
        "status": "open",
        "created_by": x_user,
        "payload": payload,
    }
