"""Dataset router.

CRUD operations for datasets.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..models import DatasetCreate, Dataset
from ..database import SessionLocal
from ..database import Base, engine

router = APIRouter()

# Dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create dataset
@router.post("/", response_model=Dataset, status_code=status.HTTP_201_CREATED)
def create_dataset(dataset_in: DatasetCreate, db: Session = Depends(get_db)):
    dataset = Dataset(**dataset_in.dict())
    db.add(dataset)
    db.commit()
    db.refresh(dataset)
    return dataset

# List datasets
@router.get("/", response_model=list[Dataset])
def list_datasets(db: Session = Depends(get_db)):
    return db.query(Dataset).all()

# Get dataset by id
@router.get("/{dataset_id}", response_model=Dataset)
def get_dataset(dataset_id: int, db: Session = Depends(get_db)):
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return dataset

# Delete dataset
@router.delete("/{dataset_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_dataset(dataset_id: int, db: Session = Depends(get_db)):
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    db.delete(dataset)
    db.commit()
    return None

__all__ = ["router"]
