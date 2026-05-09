"""Pydantic models for API payloads and responses.
"""

from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field

# User models
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool = True
    is_superuser: bool = False

    class Config:
        orm_mode = True

# Dataset models
class DatasetBase(BaseModel):
    name: str
    description: Optional[str] = None
    source_url: Optional[str] = None

class DatasetCreate(DatasetBase):
    pass

class Dataset(DatasetBase):
    id: int
    created_at: datetime
    owner_id: int

    class Config:
        orm_mode = True

# Analysis result models
class AnalysisResultBase(BaseModel):
    dataset_id: int
    summary: str
    metrics: dict

class AnalysisResultCreate(AnalysisResultBase):
    pass

class AnalysisResult(AnalysisResultBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

# Token models
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    username: Optional[str] = None

__all__ = [
    "UserBase",
    "UserCreate",
    "User",
    "DatasetBase",
    "DatasetCreate",
    "Dataset",
    "AnalysisResultBase",
    "AnalysisResultCreate",
    "AnalysisResult",
    "Token",
    "TokenData",
]
