from fastapi import FastAPI
from pydantic import BaseModel
from random import random

app = FastAPI(title="Flowbit ML Service", version="0.1.0")

class InferReq(BaseModel):
    mission_id: int

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/infer")
def infer(req: InferReq):
    anomalies = [{
        "kind":"hotspot",
        "severity": s,
        "lat": 12.90 + random()/100,
        "lon": 77.59 + random()/100,
        "details":"demo"
    } for s in ["low","med","high","low","med"]]
    return {"mission_id": req.mission_id, "anomalies": anomalies}
