from fastapi import APIRouter, Depends, HTTPException, status
from uuid import UUID
from sqlalchemy.orm import Session
from app.schemas.book import Book, BookCreate
from app.services.book_service import BookService
from app.database import get_db

router = APIRouter(prefix="/books", tags=["books"])


@router.get("/{book_id}", response_model=Book)
def read_book(
    book_id: UUID,
    db: Session = Depends(get_db)
):
    """Get a specific book by ID"""
    return BookService.get_book(db, book_id)


@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_new_book(
    book: BookCreate,
    db: Session = Depends(get_db)
):
    """Create a new book"""
    return BookService.create_book(db, book)


@router.put("/{book_id}", response_model=Book)
def update_existing_book(
    book_id: UUID,
    book: BookCreate,
    db: Session = Depends(get_db)
):
    """Update an existing book"""
    return BookService.update_book(db, book_id, book)


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_book(
    book_id: UUID,
    db: Session = Depends(get_db)
):
    """Delete a book"""
    BookService.delete_book(db, book_id)
    return None


# from fastapi import APIRouter, Depends, HTTPException, status, Query
# from uuid import UUID
# from typing import List
# from sqlalchemy.orm import Session

# from app.models.book import DBBook
# from app.schemas.book import Book, BookCreate
# from app.crud.book import (
#     get_book as crud_get_book,
#     get_books as crud_get_books,
#     create_book as crud_create_book,
#     update_book as crud_update_book,
#     delete_book as crud_delete_book
# )
# from app.database import get_db

# router = APIRouter(prefix="/api/books", tags=["books"])


# @router.get("/", response_model=List[Book], responses={
#     200: {"description": "Successful response"},
#     500: {"description": "Internal server error"}
# })
# def read_books(
#     skip: int = Query(0, ge=0, description="Number of items to skip"),
#     limit: int = Query(100, ge=1, le=200,
#                        description="Max items per page (1-200)"),
#     db: Session = Depends(get_db)
# ):
#     """Get paginated list of books"""
#     try:
#         return crud_get_books(db, skip=skip, limit=limit)
#     except HTTPException:
#         raise
#     except Exception as e:
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Unexpected error: {str(e)}"
#         )


# @router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
# def create_new_book(book: BookCreate, db: Session = Depends(get_db)):
#     """Create a new book"""
#     return crud_create_book(db, book=book)


# @router.get("/{book_id}", response_model=Book)
# def read_book(book_id: UUID, db: Session = Depends(get_db)):
#     """Get a specific book by ID"""
#     return crud_get_book(db, book_id=book_id)


# @router.put("/{book_id}", response_model=Book)
# def update_existing_book(
#     book_id: UUID,
#     book: BookCreate,
#     db: Session = Depends(get_db)
# ):
#     """Update an existing book"""
#     return crud_update_book(db, book_id=book_id, book_data=book)


# @router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_existing_book(book_id: UUID, db: Session = Depends(get_db)):
#     """Delete a book"""
#     crud_delete_book(db, book_id=book_id)
#     return None
