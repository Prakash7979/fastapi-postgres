from pydantic import BaseModel
from uuid import UUID
from typing import List, Optional


class AuthorBase(BaseModel):
    name: str
    bio: Optional[str] = None


class AuthorCreate(AuthorBase):
    pass


class AuthorResponse(AuthorBase):
    id: UUID
    books: List["BookResponse"] = []


class ReaderBase(BaseModel):
    name: str
    email: str


class ReaderCreate(ReaderBase):
    pass


class ReaderResponse(ReaderBase):
    id: UUID
    books_read: List["BookResponse"] = []


class BookBase(BaseModel):
    title: str
    description: Optional[str] = None
    rating: Optional[int] = None


class BookCreate(BookBase):
    author_id: UUID


class BookResponse(BookBase):
    id: UUID
    author: AuthorResponse
    readers: List[ReaderResponse] = []


# Update forward references using model_rebuild()
BookResponse.model_rebuild()
AuthorResponse.model_rebuild()
ReaderResponse.model_rebuild()
