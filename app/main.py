from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(title=settings.app_name)


@app.get("/")
def root():
    return {
        "message": "Bismillah! FastAPI is running successfully 🚀",
        "environment": settings.app_env,
        "debug": settings.debug,
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
