from fastapi import FastAPI

from app.schemas.health import HealthResponse

app = FastAPI(
    title="Talal Freight OS",
    description="AI-powered Freight Operations Platform",
    version="0.1.0",
)


@app.get(
    "/health",
    tags=["System"],
    response_model=HealthResponse,
)
async def health_check() -> HealthResponse:
    return HealthResponse(
        status="healthy",
        service="talal-freight-os",
        version="0.1.0",
    )


@app.get("/", tags=["System"])
async def root():
    return {
        "message": "Welcome to Talal Freight OS",
        "docs": "/docs",
        "health": "/health",
    }
