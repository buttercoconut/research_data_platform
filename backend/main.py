# main.py
from fastapi import FastAPI
from .routes import router

app = FastAPI(title="Research Data Platform API")

app.include_router(router)

# Health check
@app.get("/health")
def health_check():
    return {"status": "ok"}
