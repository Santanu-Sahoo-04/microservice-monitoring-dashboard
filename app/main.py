from fastapi import FastAPI

app = FastAPI(title="Mock Microservice")

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/metrics")
def metrics_placeholder():
    # TODO: Expose prometheus_client metrics
    return {"latency_ms": None, "error_rate": None}
