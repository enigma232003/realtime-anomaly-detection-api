import numpy as np
from typing import List, Dict, Tuple
from sklearn.ensemble import IsolationForest
from app.schemas.anomaly import TransactionEvent, AnomalyScoreResponse

class StreamingAnomalyDetector:
    def __init__(self):
        # Historical baseline transactions for online scoring
        np.random.seed(42)
        baseline_amounts = np.random.normal(50.0, 15.0, 500)
        self.history: List[float] = list(baseline_amounts)
        
        # Fit initial Isolation Forest model
        self.model = IsolationForest(n_estimators=50, contamination=0.05, random_state=42)
        self.model.fit(np.array(self.history).reshape(-1, 1))

    def score_transaction(self, event: TransactionEvent) -> AnomalyScoreResponse:
        amount = event.amount
        
        # Calculate moving Z-score
        mean = float(np.mean(self.history))
        std = float(np.std(self.history)) + 1e-6
        z_score = abs(amount - mean) / std

        # Isolation forest decision score (-1 = anomaly, 1 = normal)
        iso_pred = self.model.predict([[amount]])[0]
        iso_score = float(self.model.decision_function([[amount]])[0])
        
        # Normalize score to [0, 1] range (higher = more anomalous)
        anomaly_score = min(1.0, max(0.0, (3.0 - iso_score * 10) / 5.0))

        is_anomaly = (iso_pred == -1) or (z_score > 3.0)

        severity = "Normal"
        if z_score > 5.0 or anomaly_score > 0.8:
            severity = "Critical"
        elif z_score > 3.5 or anomaly_score > 0.6:
            severity = "High"
        elif is_anomaly:
            severity = "Medium"

        # Update historical memory buffer (keep last 1000 items)
        self.history.append(amount)
        if len(self.history) > 1000:
            self.history.pop(0)

        return AnomalyScoreResponse(
            transaction_id=event.transaction_id,
            account_id=event.account_id,
            amount=amount,
            anomaly_score=round(anomaly_score, 4),
            is_anomaly=is_anomaly,
            z_score=round(z_score, 2),
            alert_triggered=is_anomaly,
            risk_severity=severity
        )

detector_service = StreamingAnomalyDetector()
