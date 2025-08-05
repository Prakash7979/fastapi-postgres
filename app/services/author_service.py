from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from app.models import Author


class AuthorService:
    @staticmethod
    async def get_author(db: AsyncSession, author_id: UUID):
        result = await db.execute(select(Author).where(Author.id == author_id))
        return result.scalar_one_or_none()

    @staticmethod
    async def get_authors(db: AsyncSession, skip: int = 0, limit: int = 100):
        result = await db.execute(
            select(Author)
            .offset(skip)
            .limit(limit)
        )
        return result.scalars().all()
