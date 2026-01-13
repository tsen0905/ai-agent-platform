from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from app.models.task import TaskStatus

class TaskCreate(BaseModel):
    prompt: str = Field(..., min_length=5, max_length=1000)

class TaskResponse(BaseModel):
    id: str
    user_email: str
    prompt: str
    result: Optional[str] = None
    status: TaskStatus
    created_at: datetime
    executed_at: Optional[datetime] = None
    execution_time_ms: Optional[float] = None

    class Config:
        from_attributes = True
