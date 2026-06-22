from sqlalchemy import Column, Integer, String, Text
from app.database import Base

class Author(Base):
    """
    Author model storing author information.
    Has a one-to-many relationship with Book.
    """
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    bio = Column(Text, nullable=True)
    nationality = Column(String, nullable=True)
    birth_year = Column(Integer, nullable=True)