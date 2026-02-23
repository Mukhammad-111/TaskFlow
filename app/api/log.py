from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.dependencies import get_current_user
from app.models.models import User, Log
from app.services.database import get_db

router = APIRouter(prefix="/logs")


@router.get("/")
async def get_logs(
        current_user: User = Depends(get_current_user),
        db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Log).where(Log.user_id == current_user.id))
    logs = result.scalars().all()
    return logs