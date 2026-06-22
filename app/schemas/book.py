from pydantic import BaseModel
from typing import Optional, List
from app.schemas.author import Author
from app.schemas.review import Review

# Base book schema
class BookBase(BaseModel):
    title: str
    isbn: str
    description: Optional[str] = None
    genre: Optional[str] = None
    publication_year: Optional[int] = None
    available_copies: Optional[int] = 1
    total_copies: Optional[int] = 1
    author_id: int

# Schema for creating a book
class BookCreate(BookBase):
    pass

# Schema for updating a book (all fields optional)
class BookUpdate(BaseModel):
    title: Optional[str] = None
    isbn: Optional[str] = None
    description: Optional[str] = None
    genre: Optional[str] = None
    publication_year: Optional[int] = None
    available_copies: Optional[int] = None
    total_copies: Optional[int] = None
    author_id: Optional[int] = None

# Schema for returning book data (includes related data)
class Book(BookBase):
    id: int
    author: Optional[Author] = None
    reviews: Optional[List[Review]] = []
    
    class Config:
        from_attributes = True