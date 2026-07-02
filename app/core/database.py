from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.models.base import Base
from app.core.config import DATABASE_URL


engine = create_async_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

SessionLocal = async_sessionmaker(
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=True,
    bind=engine)


async def get_db():
    async with SessionLocal() as db:
        yield db



async def create_table():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)