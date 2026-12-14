
from fastapi import FastAPI

app = FastAPI(title="Attack Surface Monitoring Demo")

@app.get("/")
def home():
    return {
        "project": "Adaptive Attack Surface Monitoring",
        "message": "Public hosting demo is running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}