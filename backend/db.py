from collections.abc import AsyncIterator
from pathlib import Path

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

# SQLite does not create missing directories, and .cache is gitignored
CACHE_DIR = Path(__file__).resolve().parent.parent / ".cache"
CACHE_DIR.mkdir(exist_ok=True)

# Use the sqlite+aiosqlite dialect in the connection URL
DATABASE_URL = f"sqlite+aiosqlite:///{CACHE_DIR}/app.db"

# Each Celery task runs its own event loop, and pooled connections cannot be shared between loops
engine = create_async_engine(DATABASE_URL, echo=True, poolclass=NullPool)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


# FastAPI dependency example
async def get_session() -> AsyncIterator[AsyncSession]:
    async with async_session() as session:
        yield session
