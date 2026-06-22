from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class User(Base):
    """
    User model for authentication and authorization.
    Stores user credentials and role information.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(String, default="user")  # "user" or "admin"