from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="User Service",
    description="Marketplace User Management Service",
    version="0.1.0",
)


@app.get("/health", status_code=200)
def health_check():
    return {
        "status": "healthy",
        "service": "user-service",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/", status_code=200)
def root():
    return {
        "service": "user-service",
        "version": "0.1.0",
        "description": "Marketplace User Management Service",
    }