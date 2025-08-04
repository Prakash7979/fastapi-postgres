from fastapi import APIRouter, Depends, HTTPException, status
from uuid import UUID
from sqlalchemy.orm import Session
from ..schemas.book import Book, BookCreate
from ..crud.book import (
    get_book, get_books, create_book,
    update_book, delete_book
)
from ..database import get_db

router = APIRouter(tags=["books"])


@router.get("/", response_model=list[Book])
def read_books(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    books = get_books(db, skip=skip, limit=limit)
    return books


@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_new_book(
    book: BookCreate,
    db: Session = Depends(get_db)
):
    return create_book(db, book=book)


@router.get("/{book_id}", response_model=Book)
def read_book(
    book_id: UUID,
    db: Session = Depends(get_db)
):
    db_book = get_book(db, book_id=book_id)
    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    return db_book


@router.put("/{book_id}", response_model=Book)
def update_existing_book(
    book_id: UUID,
    book: BookCreate,
    db: Session = Depends(get_db)
):
    db_book = update_book(db, book_id=book_id, book_data=book)
    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    return db_book


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_book(
    book_id: UUID,
    db: Session = Depends(get_db)
):
    success = delete_book(db, book_id=book_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
