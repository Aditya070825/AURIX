from fastapi import FastAPI
from pydantic import BaseModel
from .engine import AutonomyMode, ServiceHealth, run_healing_loop, post_mortem

app = FastAPI(title="AURIX", description="Autonomous self-healing AI engineering platform")

class HealthIn(BaseModel):
    name: str; error_rate: float; p95_ms: float
    queue_depth: int = 0; cache_hit_rate: float = 1.0

class LoopIn(BaseModel):
    services: list[HealthIn]
    mode: AutonomyMode = AutonomyMode.APPROVAL_GATE

@app.get("/health")
def health(): return {"status": "ok", "service": "aurix-backend"}

@app.post("/healing-loop/run")
def run(payload: LoopIn):
    services = [ServiceHealth(**s.model_dump()) for s in payload.services]
    incidents = run_healing_loop(services, payload.mode)
    return {"mode": payload.mode, "incidents": [
        {**i.__dict__, "post_mortem": post_mortem(i)} for i in incidents]}
