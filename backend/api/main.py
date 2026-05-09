from fastapi import FastAPI
from .routes import router as api_router

app = FastAPI(title="Research Data Platform API")
app.include_router(api_router, prefix="/api")

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "ok"}
