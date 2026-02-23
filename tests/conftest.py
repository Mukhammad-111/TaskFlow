import asyncio

import pytest
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import sessionmaker
from starlette.testclient import TestClient

from app.main import app
from app.db.db import Base


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def db():
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory", echo=False, future=True
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    AsyncSessionLocal = sessionmaker(bind=engine,
                                class_=AsyncSession,
                                expire_on_commit=False)
    async with AsyncSessionLocal() as session:
        yield session
        await session.close()


@pytest.fixture(scope="function")
def client(db):
    from app.services import database

    async def override_get_db():
        yield db

    app.dependency_overrides[database.get_db] = override_get_db

    with TestClient(app) as tc:
        yield tc

    app.dependency_overrides.clear()