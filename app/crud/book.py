from sqlalchemy.orm import Session
from uuid import UUID
from app.models.book import DBBook


def get_book(db: Session, book_id: UUID) -> DBBook | None:
    """Get a book by ID without error handling"""
    return db.query(DBBook).filter(DBBook.id == book_id).first()


def get_books(db: Session, skip: int = 0, limit: int = 100) -> list[DBBook]:
    """Get paginated list of books"""
    limit = min(200, max(1, limit))  # Enforce reasonable limits
    skip = max(0, skip)
    return db.query(DBBook).offset(skip).limit(limit).all()


def create_book(db: Session, book_data: dict) -> DBBook:
    """Create a new book"""
    db_book = DBBook(**book_data)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def update_book(db: Session, db_book: DBBook, update_data: dict) -> DBBook:
    """Update an existing book"""
    for field, value in update_data.items():
        setattr(db_book, field, value)
    db.commit()
    db.refresh(db_book)
    return db_book


def delete_book(db: Session, db_book: DBBook) -> None:
    """Delete a book"""
    db.delete(db_book)
    db.commit()


# from sqlalchemy.orm import Session
# from uuid import UUID
# from app.models.book import DBBook
# from app.schemas.book import BookCreate
# from fastapi import HTTPException, status


# def get_book(db: Session, book_id: UUID) -> DBBook:
#     """Get single book with error handling"""
#     try:
#         book = db.query(DBBook).filter(DBBook.id == book_id).first()
#         if not book:
#             raise HTTPException(
#                 status_code=status.HTTP_404_NOT_FOUND,
#                 detail="Book not found"
#             )
#         return book
#     except Exception as e:
#         db.rollback()
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Database error: {str(e)}"
#         )


# def get_books(db: Session, skip: int = 0, limit: int = 100) -> list[DBBook]:
#     """Get paginated books with safe defaults"""
#     try:
#         # Enforce reasonable limits
#         limit = min(200, max(1, limit))
#         skip = max(0, skip)

#         return db.query(DBBook).offset(skip).limit(limit).all()
#     except Exception as e:
#         db.rollback()
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Database error: {str(e)}"
#         )


# def create_book(db: Session, book: BookCreate) -> DBBook:
#     """Create book with error handling"""
#     try:
#         db_book = DBBook(**book.model_dump())
#         db.add(db_book)
#         db.commit()
#         db.refresh(db_book)
#         return db_book
#     except Exception as e:
#         db.rollback()
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Failed to create book: {str(e)}"
#         )


# def update_book(db: Session, book_id: UUID, book_data: BookCreate) -> DBBook:
#     """Update book with error handling"""
#     try:
#         db_book = db.query(DBBook).filter(DBBook.id == book_id).first()
#         if not db_book:
#             raise HTTPException(
#                 status_code=status.HTTP_404_NOT_FOUND,
#                 detail="Book not found"
#             )

#         for key, value in book_data.model_dump().items():
#             setattr(db_book, key, value)

#         db.commit()
#         db.refresh(db_book)
#         return db_book
#     except Exception as e:
#         db.rollback()
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Failed to update book: {str(e)}"
#         )


# def delete_book(db: Session, book_id: UUID) -> bool:
#     """Delete book with error handling"""
#     try:
#         db_book = db.query(DBBook).filter(DBBook.id == book_id).first()
#         if not db_book:
#             raise HTTPException(
#                 status_code=status.HTTP_404_NOT_FOUND,
#                 detail="Book not found"
#             )

#         db.delete(db_book)
#         db.commit()
#         return True
#     except Exception as e:
#         db.rollback()
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Failed to delete book: {str(e)}"
#         )
