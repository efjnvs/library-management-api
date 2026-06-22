from pydantic import BaseModel
from typing import Optional

# Base author schema
class AuthorBase(BaseModel):
    name: str
    bio: Optional[str] = None
    nationality: Optional[str] = None
    birth_year: Optional[int] = None

# Schema for creating an author
class AuthorCreate(AuthorBase):
    pass

# Schema for updating an author (all fields optional)
class AuthorUpdate(BaseModel):
    name: Optional[str] = None
    bio: Optional[str] = None
    nationality: Optional[str] = None
    birth_year: Optional[int] = None

# Schema for returning author data
class Author(AuthorBase):
    id: int
    
    class Config:
        from_attributes = True