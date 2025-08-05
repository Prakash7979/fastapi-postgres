from fastapi import APIRouter, Depends, Query
from uuid import UUID
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import ReaderResponse
from app.services.reader_service import ReaderService
from app.database import get_db

router = APIRouter(prefix="/readers", tags=["readers"])


@router.get("/", response_model=List[ReaderResponse])
async def read_readers(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=200),
    db: AsyncSession = Depends(get_db)
):
    """Get paginated list of readers with their books"""
    return await ReaderService.get_readers(db, skip=skip, limit=limit)


@router.get("/{reader_id}", response_model=ReaderResponse)
async def read_reader(
    reader_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific reader by ID"""
    return await ReaderService.get_reader(db, reader_id=reader_id)
