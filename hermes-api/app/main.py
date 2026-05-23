from fastapi import FastAPI

from app.routers.hermes import router as hermes_router


app = FastAPI(
    title="Hermes API Wrapper",
    version="1.0.0",
    description="Internal Python API wrapper for n8n routing",
)


@app.get("/")
def root() -> dict:
    return {
        "ok": True,
        "service": "hermes-api",
        "message": "Python Hermes API wrapper is running",
    }


@app.get("/health")
def health() -> dict:
    return {
        "ok": True,
        "service": "hermes-api",
        "status": "healthy",
    }


app.include_router(hermes_router)
