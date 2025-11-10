from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    priority: Optional[str] = "medium"  # 'low', 'medium', 'high'


class TodoCreate(TodoBase):
    assigned_to: Optional[str] = None  # user_id


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    priority: Optional[str] = None
    completed: Optional[bool] = None


class TodoResponse(TodoBase):
    id: str
    assigned_to: str
    created_by: str
    organization_id: str
    completed: bool = False
    created_at: datetime
    completed_at: Optional[datetime] = None
    created_by_ai: bool = False
    ai_context: Optional[str] = None  # Context about why AI created this todo

    class Config:
        from_attributes = True
