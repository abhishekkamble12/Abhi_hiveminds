from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from fastapi import Request
from app.core.config import settings

# Database URLs
ASYNC_DATABASE_URL = settings.DATABASE_URL
SYNC_DATABASE_URL = ASYNC_DATABASE_URL.replace("+aiosqlite", "")

# Engines
engine = create_async_engine(ASYNC_DATABASE_URL, echo=False, future=True)
sync_engine = create_engine(SYNC_DATABASE_URL, echo=False, connect_args={"check_same_thread": False} if "sqlite" in SYNC_DATABASE_URL else {})

# Session makers
async_session_maker = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
SyncSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=sync_engine)

Base = declarative_base()

async def get_db(request: Request = None):
    """
    Dynamically yield either a sync Session or an async AsyncSession
    depending on which endpoint path is calling it.
    """
    use_sync = False
    if request:
        path = request.url.path.lower()
        sync_paths = ["/social", "/feed", "/videos", "/auth", "/users"]
        if any(p in path for p in sync_paths):
            use_sync = True
            
    if use_sync:
        db = SyncSessionLocal()
        try:
            yield db
        finally:
            db.close()
    else:
        async with async_session_maker() as db:
            try:
                yield db
            except Exception:
                await db.rollback()
                raise
            finally:
                await db.close()
