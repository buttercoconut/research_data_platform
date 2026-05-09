# backend/api/main.py
from fastapi import FastAPI
from .routes import router as api_router
from .config import settings

app = FastAPI(title=settings.PROJECT_NAME, description=settings.PROJECT_DESCRIPTION)
app.include_router(api_router, prefix="/api")

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok"}
