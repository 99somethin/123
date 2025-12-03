from app.database import async_session


async def get_current_db():
    async with async_session() as session:
        yield session