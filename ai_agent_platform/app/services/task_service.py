import logging
from datetime import datetime, timezone
from typing import List, Optional
from app.models.task import AgentTask, TaskStatus
from app.models.user import User, UserRole
from app.schemas.task import TaskCreate
from app.antigravity_agent.engine import agent_engine

logger = logging.getLogger(__name__)

async def create_task(user: User, task_in: TaskCreate) -> AgentTask:
    task = AgentTask(
        user_email=user.email,
        prompt=task_in.prompt,
        status=TaskStatus.PENDING
    )
    await task.create()
    return task

async def process_task(task_id: str):
    """
    Background task to execute the agent.
    """
    task = await AgentTask.get(task_id)
    if not task:
        return

    logger.info(f"Starting execution for task {task_id}")
    start_time = datetime.now(timezone.utc)
    try:
        # Check for simple injection before execution if not already done in engine
        # But engine handles it.
        result = await agent_engine.execute(task.prompt)
        task.result = result
        task.status = TaskStatus.COMPLETED
    except ValueError as e:
        task.result = f"Security Error: {str(e)}"
        task.status = TaskStatus.FAILED
    except Exception as e:
        task.result = f"Execution Error: {str(e)}"
        task.status = TaskStatus.FAILED
    
    end_time = datetime.now(timezone.utc)
    task.executed_at = end_time
    task.execution_time_ms = (end_time - start_time).total_seconds() * 1000
    await task.save()
    logger.info(f"Task {task_id} finished with status {task.status}")

async def get_tasks(user: User) -> List[AgentTask]:
    if user.role == UserRole.ADMIN:
        return await AgentTask.find_all().to_list()
    return await AgentTask.find(AgentTask.user_email == user.email).to_list()

async def get_task(task_id: str, user: User) -> Optional[AgentTask]:
    task = await AgentTask.get(task_id)
    if not task:
        return None
    if user.role != UserRole.ADMIN and task.user_email != user.email:
        return None
    return task
