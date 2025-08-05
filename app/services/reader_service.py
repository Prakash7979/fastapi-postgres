from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from app.models import Reader


class ReaderService:
    @staticmethod
    async def get_reader(db: AsyncSession, reader_id: UUID):
        result = await db.execute(select(Reader).where(Reader.id == reader_id))
        return result.scalar_one_or_none()

    @staticmethod
    async def get_readers(db: AsyncSession, skip: int = 0, limit: int = 100):
        result = await db.execute(
            select(Reader)
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()
