from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db


router = APIRouter(tags=["health"])

from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db

router = APIRouter(tags=["health"])

@router.get("/healthz")
async def healthz(db: AsyncSession = Depends(get_db)):
    db_ok = False
    vector_ok = False
    try:
        await db.execute(text("SELECT 1"))
        db_ok = True
        result = await db.execute(
            text("SELECT extversion FROM pg_extension WHERE extname = 'vector'")
        )
        vector_ok = result.scalar() is not None
    except Exception:
        pass
    return {
        "status": "ok" if (db_ok and vector_ok) else "degraded",
        "database": db_ok,
        "pgvector": vector_ok,
    }