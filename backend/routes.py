# routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import database, models, schemas
from .database import SessionLocal

router = APIRouter(prefix="/api", tags=["research"])

# Dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CRUD for Research
@router.post("/research", response_model=schemas.Research)
def create_research(research: schemas.ResearchCreate, db: Session = Depends(get_db)):
    db_research = database.ResearchDB(**research.dict())
    db.add(db_research)
    db.commit()
    db.refresh(db_research)
    return db_research

@router.get("/research/{research_id}", response_model=schemas.Research)
def read_research(research_id: int, db: Session = Depends(get_db)):
    db_research = db.query(database.ResearchDB).filter(database.ResearchDB.id == research_id).first()
    if db_research is None:
        raise HTTPException(status_code=404, detail="Research not found")
    return db_research

# Similar endpoints for Dataset and Experiment can be added
