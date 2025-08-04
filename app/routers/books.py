from fastapi import APIRouter, Depends, HTTPException, status
from uuid import UUID
from typing import List
from sqlalchemy.orm import Session

from app.models.book import DBBook
from app.schemas.book import Book, BookCreate
from app.crud.book import (
    get_book as crud_get_book,
    get_books as crud_get_books,
    create_book as crud_create_book,
    update_book as crud_update_book,
    delete_book as crud_delete_book
)
from app.database import get_db

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/", response_model=List[Book])
def read_books(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all books with pagination"""
    books = crud_get_books(db, skip=skip, limit=limit)
    return books


@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_new_book(
    book: BookCreate,
    db: Session = Depends(get_db)
):
    """Create a new book"""
    return crud_create_book(db, book=book)


@router.get("/{book_id}", response_model=Book)
def read_book(
    book_id: UUID,
    db: Session = Depends(get_db)
):
    """Get a specific book by ID"""
    db_book = crud_get_book(db, book_id=book_id)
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
    """Update an existing book"""
    db_book = crud_update_book(db, book_id=book_id, book_data=book)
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
    """Delete a book"""
    success = crud_delete_book(db, book_id=book_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )


# @router.get("/", response_model=list[Book])
# def read_books(
#     skip: int = 0,
#     limit: int = 100,
#     db: Session = Depends(get_db)
# ):
#     books = get_books(db, skip=skip, limit=limit)
#     return books


# @router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
# def create_new_book(
#     book: BookCreate,
#     db: Session = Depends(get_db)
# ):
#     return create_book(db, book=book)


# @router.get("/{book_id}", response_model=Book)
# def read_book(
#     book_id: UUID,
#     db: Session = Depends(get_db)
# ):
#     db_book = get_book(db, book_id=book_id)
#     if not db_book:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Book not found"
#         )
#     return db_book


# @router.put("/{book_id}", response_model=Book)
# def update_existing_book(
#     book_id: UUID,
#     book: BookCreate,
#     db: Session = Depends(get_db)
# ):
#     db_book = update_book(db, book_id=book_id, book_data=book)
#     if not db_book:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Book not found"
#         )
#     return db_book


# @router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_existing_book(
#     book_id: UUID,
#     db: Session = Depends(get_db)
# ):
#     success = delete_book(db, book_id=book_id)
#     if not success:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Book not found"
#         )
