from pydantic import BaseModel, Field
from typing import Optional

# Base review schema
class ReviewBase(BaseModel):
    rating: int = Field(ge=1, le=5)  # Between 1 and 5
    comment: Optional[str] = None

# Schema for creating a review
class ReviewCreate(ReviewBase):
    book_id: int

# Schema for returning review data
class Review(ReviewBase):
    id: int
    book_id: int
    user_id: int
    
    class Config:
        from_attributes = True