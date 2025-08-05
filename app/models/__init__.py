from sqlalchemy import Column, String, Integer, ForeignKey, Table
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database import Base

import uuid


class Author(Base):
    __tablename__ = "authors"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    bio = Column(String(500))
    books = relationship("Book", back_populates="author")


class Reader(Base):
    __tablename__ = "readers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True)
    books_read = relationship(
        "Book", secondary="reader_books", back_populates="readers")


class Book(Base):
    __tablename__ = "books"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(100), nullable=False)
    description = Column(String(500))
    rating = Column(Integer)
    author_id = Column(UUID(as_uuid=True), ForeignKey("authors.id"))
    author = relationship("Author", back_populates="books")
    readers = relationship(
        "Reader", secondary="reader_books", back_populates="books_read")


# Association table for many-to-many relationship
reader_books = Table(
    "reader_books",
    Base.metadata,
    Column("reader_id", UUID(as_uuid=True), ForeignKey("readers.id")),
    Column("book_id", UUID(as_uuid=True), ForeignKey("books.id"))
)
