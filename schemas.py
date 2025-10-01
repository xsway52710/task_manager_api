from pydantic import BaseModel
from typing import Optional
from datetime import date

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[date] = None
    completed: bool = False

class TaskCreate(TaskBase):
    pass

class TaskUpdate(Optional):
    pass

class TaskResponse(TaskBase):
    id: int

    class Config:
        orm_mode = True