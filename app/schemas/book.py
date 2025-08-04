from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional


class BookBase(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=101)

    class Config:
        from_attributes = True


class BookCreate(BookBase):
    id: Optional[UUID] = None


class Book(BookBase):
    id: UUID
