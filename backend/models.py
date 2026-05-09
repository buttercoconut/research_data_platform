# models.py
from pydantic import BaseModel, Field
from typing import List, Optional

class ResearchBase(BaseModel):
    title: str = Field(..., example="Gene Expression Study")
    description: Optional[str] = Field(None, example="Study of gene expression in cancer cells")
    principal_investigator: str = Field(..., example="Dr. Kim")

class ResearchCreate(ResearchBase):
    pass

class Research(ResearchBase):
    id: int
    class Config:
        orm_mode = True

class DatasetBase(BaseModel):
    name: str
    description: Optional[str]
    research_id: int

class DatasetCreate(DatasetBase):
    pass

class Dataset(DatasetBase):
    id: int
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
    class Config:
        orm_mode = True
