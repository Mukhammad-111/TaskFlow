from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.dependencies import get_current_user
from app.logs.logs import log_action
from app.models.models import Task, User
from app.schemas.task import CreateTask, CreateTaskResponse, UpdateTask, UpdateTaskResponse
from app.services.database import get_db

router = APIRouter(prefix="/tasks")

@router.get("/")
async def get_tasks(
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Task).where(Task.user_id == current_user.id))

    tasks = result.scalars().all()

    return tasks


@router.post("/")
async def create_task(
        data: CreateTask,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db),
) -> CreateTaskResponse:
    task = Task(title=data.title, user_id=current_user.id)

    db.add(task)
    await db.commit()
    await db.refresh(task)
    await log_action(db=db, user_id=current_user.id,
                     action=f"создал задачу: {data.title}")
    return {
        "id": task.id,
        "title": task.title,
        "is_done": task.is_done}


@router.patch("/{task_id}")
async def update_task(
        task_id: int,
        data: UpdateTask,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
) -> UpdateTaskResponse:
    task = await db.get(Task, task_id)
    if not task or task.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Task not found")

    task.title = data.title
    task.is_done = data.is_done
    await db.commit()
    await log_action(db=db, user_id=task.user_id, action=f"обновил задачу: {task.title}")
    return {
          "id": task.id,
          "title": task.title,
          "is_done": task.is_done
        }


@router.delete("/{task_id}")
async def delete_task(
        task_id: int,
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    task = await db.get(Task, task_id)
    if not task or task.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Task not found")
    title = task.title
    await db.delete(task)
    await db.commit()
    await log_action(db=db, user_id=task.user_id, action=f"удалил задачу: {title}")