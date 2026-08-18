import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Real-Time Transaction Anomaly Detection API"
    API_V1_STR: str = "/api/v1"
    ANOMALY_Z_THRESHOLD: float = 3.0

    class Config:
        case_sensitive = True

settings = Settings()
