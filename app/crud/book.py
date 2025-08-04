from sqlalchemy.orm import Session
from uuid import UUID
from app.models.book import DBBook
from app.schemas.book import BookCreate


def get_book(db: Session, book_id: UUID):
    return db.query(DBBook).filter(DBBook.id == book_id).first()


def get_books(db: Session, skip: int = 0, limit: int = 100):
    return db.query(DBBook).offset(skip).limit(limit).all()


def create_book(db: Session, book: BookCreate):
    db_book = DBBook(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def update_book(db: Session, book_id: UUID, book_data: BookCreate):
    db_book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if db_book:
        for key, value in book_data.model_dump().items():
            setattr(db_book, key, value)
        db.commit()
        db.refresh(db_book)
    return db_book


def delete_book(db: Session, book_id: UUID):
    db_book = db.query(DBBook).filter(DBBook.id == book_id).first()
    if db_book:
        db.delete(db_book)
        db.commit()
    return db_book
