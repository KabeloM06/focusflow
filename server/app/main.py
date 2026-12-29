from fastapi import FastAPI

app = FastAPI(
    title="FocusFlow API",
    description="API for the FocusFlow personal organiser.",
    version="0.1.0",
)


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "message": "Welcome to FocusFlow API",
        "version": "0.1.0",
    }


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
    }
