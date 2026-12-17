from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="API for managing AI usage, wallets, users, and organizations.",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)


@app.get("/", tags=["General"])
def read_root():
    return {"message": f"{settings.APP_NAME} is running successfully."}


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
    }
