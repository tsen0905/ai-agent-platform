from datetime import datetime, timezone
from typing import Optional
from beanie import Document
from pydantic import Field
from enum import Enum

class TaskStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"

class AgentTask(Document):
    user_email: str  # Link to user email is easier for this scale than generic ID
    prompt: str
    result: Optional[str] = None
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    executed_at: Optional[datetime] = None
    execution_time_ms: Optional[float] = None

    class Settings:
        name = "agent_tasks"
