
from fastapi import FastAPI

app = FastAPI(
    title="NexaFlow AI",
    description="AI-powered Business Support Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to NexaFlow AI",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "NexaFlow AI"
    }
