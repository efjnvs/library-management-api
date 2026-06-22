from pydantic import BaseModel, EmailStr
from typing import Optional

# Base user schema (shared fields)
class UserBase(BaseModel):
    username: str
    email: EmailStr

# Schema for creating a new user
class UserCreate(UserBase):
    password: str

# Schema for returning user data (hides password)
class User(UserBase):
    id: int
    is_active: bool
    role: str
    
    class Config:
        from_attributes = True

# Schema for login request
class UserLogin(BaseModel):
    username: str
    password: str

# Schema for JWT token response
class Token(BaseModel):
    access_token: str
    token_type: str

# Schema for token payload
class TokenData(BaseModel):
    username: Optional[str] = None