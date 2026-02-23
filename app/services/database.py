from app.db.db import new_session


async def get_db():
    async with new_session() as session:
        yield session