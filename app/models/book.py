from sqlalchemy import Column, Integer, String, Text, ForeignKey, Float, Date
from sqlalchemy.orm import relationship
from app.database import Base

class Book(Base):
    """
    Book model with relationships to Author and Reviews.
    """
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    isbn = Column(String, unique=True, index=True, nullable=False)
    description = Column(Text, nullable=True)
    genre = Column(String, nullable=True)
    publication_year = Column(Integer, nullable=True)
    available_copies = Column(Integer, default=1)
    total_copies = Column(Integer, default=1)
    
    # Foreign Key to Author (Many-to-One)
    author_id = Column(Integer, ForeignKey("authors.id"), nullable=False)
    
    # Relationships
    author = relationship("Author", backref="books")
    reviews = relationship("Review", back_populates="book", cascade="all, delete-orphan")