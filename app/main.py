from fastapi import FastAPI

app = FastAPI(
    title="DriftGuard",
    description="API Contract Drift & Breaking-Change Detector",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok", "service":" DriftGuard"}
