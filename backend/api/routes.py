# backend/api/routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from .models import (
    ResearchCreate, Research, DatasetCreate, Dataset,
    ExperimentCreate, Experiment, ResearcherCreate, Researcher
)
from typing import List
from datetime import datetime

router = APIRouter()

# In-memory stores for demo purposes
research_db: List[Research] = []
dataset_db: List[Dataset] = []
experiment_db: List[Experiment] = []
researcher_db: List[Researcher] = []

# Helper to generate incremental IDs
def _next_id(db: List) -> int:
    return len(db) + 1

# Research endpoints
@router.post("/researches", response_model=Research, status_code=status.HTTP_201_CREATED)
async def create_research(research: ResearchCreate):
    new = Research(**research.dict(), id=_next_id(research_db), created_at=datetime.utcnow())
    research_db.append(new)
    return new

@router.get("/researches", response_model=List[Research])
async def list_researches():
    return research_db

@router.get("/researches/{research_id}", response_model=Research)
async def get_research(research_id: int):
    for r in research_db:
        if r.id == research_id:
            return r
    raise HTTPException(status_code=404, detail="Research not found")

# Dataset endpoints
@router.post("/datasets", response_model=Dataset, status_code=status.HTTP_201_CREATED)
async def create_dataset(dataset: DatasetCreate):
    # Validate research exists
    if not any(r.id == dataset.research_id for r in research_db):
        raise HTTPException(status_code=400, detail="Research ID does not exist")
    new = Dataset(**dataset.dict(), id=_next_id(dataset_db), created_at=datetime.utcnow())
    dataset_db.append(new)
    return new

@router.get("/datasets", response_model=List[Dataset])
async def list_datasets():
    return dataset_db

# Experiment endpoints
@router.post("/experiments", response_model=Experiment, status_code=status.HTTP_201_CREATED)
async def create_experiment(exp: ExperimentCreate):
    if not any(d.id == exp.dataset_id for d in dataset_db):
        raise HTTPException(status_code=400, detail="Dataset not found")
    new = Experiment(**exp.dict(), id=_next_id(experiment_db), result={}, created_at=datetime.utcnow())
    experiment_db.append(new)
    return new

@router.get("/experiments", response_model=List[Experiment])
async def list_experiments():
    return experiment_db

# Researcher endpoints (minimal)
@router.post("/researchers", response_model=Researcher, status_code=status.HTTP_201_CREATED)
async def create_researcher(researcher: ResearcherCreate):
    new = Researcher(**researcher.dict(), id=_next_id(researcher_db), created_at=datetime.utcnow())
    researcher_db.append(new)
    return new

@router.get("/researchers", response_model=List[Researcher])
async def list_researchers():
    return researcher_db
