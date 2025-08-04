from sqlalchemy import Column, String, Integer
from sqlalchemy.dialects.postgresql import UUID
import uuid
from .base import Base


class DBBook(Base):
    __tablename__ = "books"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String, nullable=False)
    author = Column(String(100), nullable=False)
    description = Column(String(100), nullable=False)
    rating = Column(Integer, nullable=False)
