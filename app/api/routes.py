from typing import List
from fastapi import APIRouter, HTTPException
from app.schemas.anomaly import TransactionEvent, AnomalyScoreResponse
from app.services.detector import detector_service

router = APIRouter()
scored_history: List[AnomalyScoreResponse] = []

@router.post("/stream/score", response_model=AnomalyScoreResponse)
def score_realtime_transaction(event: TransactionEvent):
    if event.amount <= 0:
        raise HTTPException(status_code=400, detail="Transaction amount must be positive.")
    
    score = detector_service.score_transaction(event)
    scored_history.append(score)
    return score

@router.get("/anomalies/history", response_model=List[AnomalyScoreResponse])
def get_anomaly_history():
    return [res for res in scored_history if res.is_anomaly]
