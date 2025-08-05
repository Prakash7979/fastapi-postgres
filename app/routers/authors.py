from fastapi import APIRouter, Depends, Query
from uuid import UUID
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import AuthorResponse
from app.services.author_service import AuthorService
from app.database import get_db

router = APIRouter(prefix="/authors", tags=["authors"])


@router.get("/", response_model=List[AuthorResponse])
async def read_authors(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    db: AsyncSession = Depends(get_db)
):
    """Get paginated list of authors with their books"""
    return await AuthorService.get_authors(db, skip=skip, limit=limit)


@router.get("/{author_id}", response_model=AuthorResponse)
async def read_author(
    author_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific author by ID"""
    return await AuthorService.get_author(db, author_id=author_id)
