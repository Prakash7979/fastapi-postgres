from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from app.crud.book import (
    get_book as crud_get_book,
    create_book as crud_create_book,
    update_book as crud_update_book,
    delete_book as crud_delete_book
)
from app.schemas.book import BookCreate


class BookService:
    @staticmethod
    def get_book(db: Session, book_id: UUID):
        book = crud_get_book(db, book_id)
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Book not found"
            )
        return book

    @staticmethod
    def create_book(db: Session, book_data: BookCreate):
        try:
            return crud_create_book(db, book_data.model_dump())
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create book: {str(e)}"
            )

    @staticmethod
    def update_book(db: Session, book_id: UUID, update_data: BookCreate):
        # Reuses get_book with 404 check
        book = BookService.get_book(db, book_id)
        try:
            return crud_update_book(db, book, update_data.model_dump())
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to update book: {str(e)}"
            )

    @staticmethod
    def delete_book(db: Session, book_id: UUID):
        # Reuses get_book with 404 check
        book = BookService.get_book(db, book_id)
        try:
            crud_delete_book(db, book)
        except Exception as e:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to delete book: {str(e)}"
            )


# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy import select
# from uuid import UUID
# from app.models import Book, Author, Reader
# from app.schemas import BookCreate
# from fastapi import HTTPException, status


# class BookService:
#     @staticmethod
#     async def get_book(db: AsyncSession, book_id: UUID):
#         result = await db.execute(select(Book).where(Book.id == book_id))
#         return result.scalar_one_or_none()

#     @staticmethod
#     async def get_books(db: AsyncSession, skip: int = 0, limit: int = 100):
#         result = await db.execute(
#             select(Book)
#             .offset(skip)
#             .limit(limit)
#         )
#         return result.scalars().all()

#     @staticmethod
#     async def create_book(db: AsyncSession, book_data: BookCreate):
#         # Verify author exists
#         author = await AuthorService.get_author(db, book_data.author_id)
#         if not author:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="Author not found"
#             )

#         book = Book(**book_data.dict())
#         db.add(book)
#         await db.commit()
#         await db.refresh(book)
#         return book
