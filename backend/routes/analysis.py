"""Analysis router.

Endpoints to trigger data analysis and retrieve results.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..models import AnalysisResultCreate, AnalysisResult
from ..database import SessionLocal

router = APIRouter()

# Dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Trigger analysis (placeholder)
@router.post("/run", response_model=AnalysisResult)
def run_analysis(result_in: AnalysisResultCreate, db: Session = Depends(get_db)):
    # In a real system, you would enqueue a job or call a worker.
    # Here we just store the result directly.
    analysis = AnalysisResult(**result_in.dict())
    db.add(analysis)
    db.commit()
    db.refresh(analysis)
    return analysis

# Get analysis results
@router.get("/", response_model=list[AnalysisResult])
def list_results(db: Session = Depends(get_db)):
    return db.query(AnalysisResult).all()

__all__ = ["router"]
