from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession, create_async_engine

from sqlalchemy.orm import DeclarativeBase

from app.config import settings

db_path = settings.db_url

async_engine = create_async_engine(url=db_path)

async_session  = async_sessionmaker(bind=async_engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass
