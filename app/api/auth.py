from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password, verify_password, create_access_token
from app.logs.logs import log_action
from app.models.models import User
from app.schemas.auth import UserRegister, UserRegisterResponse, UserLogin, UserLoginResponse
from app.services.database import get_db

router = APIRouter(prefix="/auth")

@router.post("/register")
async def register(
    data: UserRegister,
    db: AsyncSession = Depends(get_db)
) -> UserRegisterResponse:
    result = await db.execute(select(User).where(User.email == data.email))
    existing = result.scalar_one_or_none()

    if existing:
        raise HTTPException(status_code=409, detail="Email already existing")

    hashed_password = hash_password(data.password)

    user = User(name=data.name, email=data.email, password_hash=hashed_password)
    db.add(user)
    await db.commit()
    await db.refresh(user)

    await log_action(db=db, user_id=user.id, action="зарегистрировался")

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email
    }


@router.post("/login")
async def login(
        data: UserLogin,
        db: AsyncSession = Depends(get_db)
) -> UserLoginResponse:
    result = await db.execute(select(User).where(User.email == data.email))
    user_db = result.scalar_one_or_none()
    if not user_db or not verify_password(data.password, user_db.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token({"sub": str(user_db.id)})
    await log_action(db=db, user_id=user_db.id, action="вошёл в систему")

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }