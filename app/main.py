from fastapi import FastAPI, HTTPException

from .engine import recommend, summarize
from .models import AnalyzeRequest, SimulateRequest
from .simulator import simulate

app = FastAPI(title="Product Evolution OS", version="1.0.0")


@app.get("/health")
def health() -> dict:
    return {"ok": True, "name": "product-evolution-os"}


@app.post("/v1/analyze")
def analyze(req: AnalyzeRequest) -> dict:
    return summarize(req.events)


@app.post("/v1/recommend")
def recommend_endpoint(req: AnalyzeRequest) -> dict:
    return recommend(req.events)


@app.post("/v1/simulate")
def simulate_endpoint(req: SimulateRequest) -> dict:
    try:
        return simulate(req.events, req.proposal)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
