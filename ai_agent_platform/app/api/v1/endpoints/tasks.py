from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, Request
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.api import deps
from app.models.user import User
from app.schemas.task import TaskCreate, TaskResponse
from app.services import task_service
from app.core.limiter import limiter

router = APIRouter()

@router.post("/", response_model=TaskResponse, status_code=201)
@limiter.limit("10/minute")
async def submit_task(
    request: Request,
    task_in: TaskCreate,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Submit a new task for the AI Agent.
    Includes Rate Limiting: 10 requests per minute per user/IP.
    """
    task = await task_service.create_task(current_user, task_in)
    background_tasks.add_task(task_service.process_task, str(task.id))
    return task

@router.get("/", response_model=List[TaskResponse])
async def list_tasks(
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    List tasks. Admins see all tasks, regular users see only their own.
    """
    return await task_service.get_tasks(current_user)

@router.get("/{task_id}", response_model=TaskResponse)
async def get_task_details(
    task_id: str,
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get specific task details.
    """
    task = await task_service.get_task(task_id, current_user)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found or access denied")
    return task
