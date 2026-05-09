from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from .models import Research, Dataset, Experiment, User, DatasetCreate, ExperimentCreate, UserCreate

router = APIRouter()

# In-memory stores for demo purposes
research_db: List[Research] = []
dataset_db: List[Dataset] = []
experiment_db: List[Experiment] = []
user_db: List[User] = []

# ---------- Research Endpoints ----------
@router.post("/research", response_model=Research)
async def create_research(research: Research):
    research_db.append(research)
    return research

@router.get("/research", response_model=List[Research])
async def list_research():
    return research_db

# ---------- Dataset Endpoints ----------
@router.post("/datasets", response_model=Dataset)
async def create_dataset(dataset: DatasetCreate):
    new_id = len(dataset_db) + 1
    new_dataset = Dataset(id=new_id, **dataset.dict())
    dataset_db.append(new_dataset)
    return new_dataset

@router.get("/datasets", response_model=List[Dataset])
async def list_datasets():
    return dataset_db

# ---------- Experiment Endpoints ----------
@router.post("/experiments", response_model=Experiment)
async def create_experiment(exp: ExperimentCreate):
    new_id = len(experiment_db) + 1
    new_exp = Experiment(id=new_id, **exp.dict())
    experiment_db.append(new_exp)
    return new_exp

@router.get("/experiments", response_model=List[Experiment])
async def list_experiments():
    return experiment_db

# ---------- User Endpoints (simplified) ----------
@router.post("/users", response_model=User)
async def create_user(user: UserCreate):
    new_id = len(user_db) + 1
    hashed = "hashed_" + user.password  # placeholder
    new_user = User(id=new_id, username=user.username, email=user.email, role=user.role, hashed_password=hashed)
    user_db.append(new_user)
    return new_user

@router.get("/users", response_model=List[User])
async def list_users():
    return user_db
