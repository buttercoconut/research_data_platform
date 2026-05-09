from pydantic import BaseModel, Field
from typing import List, Optional

class Research(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    principal_investigator: str
    start_date: str
    end_date: Optional[str] = None

class Dataset(BaseModel):
    id: int
    research_id: int
    name: str
    description: Optional[str] = None
    created_at: str

class Experiment(BaseModel):
    id: int
    dataset_id: int
    name: str
    parameters: dict
    results: dict
    performed_at: str

class User(BaseModel):
    id: int
    username: str
    email: str
    role: str
    hashed_password: str

class DatasetCreate(BaseModel):
    research_id: int
    name: str
    description: Optional[str] = None

class ExperimentCreate(BaseModel):
    dataset_id: int
    name: str
    parameters: dict
    results: dict

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    role: str
