# Real-Time Transaction Anomaly Detection API 🚨💳

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100.0%2B-green.svg)](https://fastapi.tiangolo.com/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3.0%2B-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A real-time financial transaction anomaly and fraud detection engine powered by **Isolation Forest** and **Moving Z-Score** statistical thresholds.

---

## 🌟 Key Features

- **Dual-Model Anomaly Scoring**: Combines non-parametric **Isolation Forest** outlier trees with rolling **Z-Score** distance scoring.
- **Risk Severity Categorization**: Automatically classifies stream transactions into **Normal**, **Low**, **Medium**, **High**, or **Critical**.
- **Anomaly History Registry**: Exposes endpoints for reviewing past detected anomalies.
- **RESTful API**: Fast HTTP endpoint delivery with Swagger UI documentation.
- **Container Ready**: Production container setup with Docker Compose.

---

## 🏗️ Architecture Overview

```mermaid
graph TD
    A[Incoming Transaction Event] --> B[Moving Z-Score Calculator]
    A --> C[Isolation Forest Model]
    B -->|Z-Score > 3.0| D[Anomaly Evaluator]
    C -->|Outlier Tree Pred| D
    D -->|Assign Severity| E{Is Anomaly?}
    E -->|Yes| F[Trigger Alert & Store in Anomaly Registry]
    E -->|No| G[Normal Transaction Response]
```

---

## 🚀 Quickstart

### 1. Installation

```bash
git clone https://github.com/enigma232003/realtime-anomaly-detection-api.git
cd realtime-anomaly-detection-api

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Run API Server

```bash
uvicorn app.main:app --reload --port 8000
```
Swagger UI: `http://localhost:8000/docs`.

---

## 📖 API Usage Example

### Score Streaming Transaction (`POST /api/v1/stream/score`)

```bash
curl -X POST "http://localhost:8000/api/v1/stream/score" \
     -H "Content-Type: application/json" \
     -d '{
       "transaction_id": "tx-123",
       "account_id": "acc-998",
       "amount": 9500.00,
       "location": "FOREIGN_IP",
       "device_id": "unknown_device"
     }'
```

---

## 🧪 Automated Tests

```bash
pytest tests/ -v
```

---

## 🐳 Docker Deployment

```bash
docker-compose up --build -d
```
