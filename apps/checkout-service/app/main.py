from fastapi import FastAPI, HTTPException
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response
import os
import time

app = FastAPI(title="Checkout Service", version="0.1.0")

REQUESTS = Counter("checkout_requests_total", "Checkout requests", ["path", "status"])
LATENCY = Histogram("checkout_request_duration_seconds", "Checkout request latency")
FAIL_MODE = os.getenv("CHECKOUT_FAIL_MODE", "false").lower() == "true"

@app.get("/health")
async def health():
    return {"status": "ok", "service": "checkout-service"}

@app.get("/ready")
async def ready():
    return {"status": "ready", "service": "checkout-service"}

@app.post("/checkout")
async def checkout(payload: dict):
    start = time.time()
    try:
        if FAIL_MODE or payload.get("payment_method") is None:
            REQUESTS.labels(path="/checkout", status="500").inc()
            raise HTTPException(status_code=500, detail="payment_method is required")
        REQUESTS.labels(path="/checkout", status="200").inc()
        return {"status": "authorized", "order_id": payload.get("order_id", "ORD-1001")}
    finally:
        LATENCY.observe(time.time() - start)

@app.get("/metrics")
async def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
