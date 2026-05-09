# backend/api/models.py
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ResearcherBase(BaseModel):
    name: str = Field(..., example="Dr. Kim")
    email: str = Field(..., example="kim@example.com")

class ResearcherCreate(ResearcherBase):
    pass

class Researcher(ResearcherBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True

class DatasetBase(BaseModel):
    name: str
    description: Optional[str] = None
    research_id: int

class DatasetCreate(DatasetBase):
    pass

class Dataset(DatasetBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True

class ExperimentBase(BaseModel):
    name: str
    dataset_id: int
    parameters: dict

class ExperimentCreate(ExperimentBase):
    pass

class Experiment(ExperimentBase):
    id: int
    result: dict
    created_at: datetime
    class Config:
        orm_mode = True

class ResearchBase(BaseModel):
    title: str
    description: Optional[str] = None
    principal_investigator_id: int

class ResearchCreate(ResearchBase):
    pass

class Research(ResearchBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True
