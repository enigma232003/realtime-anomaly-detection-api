from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field
from datetime import datetime

class TransactionEvent(BaseModel):
    transaction_id: str
    account_id: str
    amount: float
    location: str
    device_id: str

class AnomalyScoreResponse(BaseModel):
    transaction_id: str
    account_id: str
    amount: float
    anomaly_score: float  # Scale 0.0 (normal) to 1.0 (highly suspicious)
    is_anomaly: bool
    z_score: float
    alert_triggered: bool
    risk_severity: str  # "Normal", "Low", "Medium", "High", "Critical"
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
