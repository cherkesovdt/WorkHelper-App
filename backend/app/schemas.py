# schemas.py
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# Pydantic models for request/response validation

class UserBase(BaseModel):
    telegram_username: Optional[str]
    full_name: str
    is_teamlead: bool
    earnings: int

class UserCreate(UserBase):
    id: int

class UserResponse(UserBase):
    id: int
    class Config:
        orm_mode = True

class TaskBase(BaseModel):
    title: str
    description: Optional[str]
    deadline: Optional[str]
    is_urgent: bool
    complexity: int
    assignee_id: Optional[int]
    status: Optional[str]

class TaskCreate(TaskBase):
    pass

class TaskResponse(TaskBase):
    id: int
    created_at: datetime
    class Config:
        orm_mode = True

class TaskUpdate(BaseModel):
    status: str
    rating: Optional[int] = None
    assignee_id: Optional[int] = None
