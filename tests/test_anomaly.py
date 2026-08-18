import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"

def test_normal_transaction_scoring():
    payload = {
        "transaction_id": "tx-101",
        "account_id": "acc-500",
        "amount": 52.50,
        "location": "NY_US",
        "device_id": "dev-998"
    }
    res = client.post("/api/v1/stream/score", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["is_anomaly"] is False
    assert data["risk_severity"] == "Normal"

def test_extreme_anomaly_scoring():
    payload = {
        "transaction_id": "tx-999",
        "account_id": "acc-500",
        "amount": 10000.00,  # 10k vs 50 baseline -> extreme anomaly
        "location": "FOREIGN_IP",
        "device_id": "dev-000"
    }
    res = client.post("/api/v1/stream/score", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["is_anomaly"] is True
    assert data["risk_severity"] in ["High", "Critical"]

def test_anomaly_history_endpoint():
    res = client.get("/api/v1/anomalies/history")
    assert res.status_code == 200
    history = res.json()
    assert len(history) >= 1
    assert history[0]["transaction_id"] == "tx-999"
