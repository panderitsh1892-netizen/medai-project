from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

# Shared properties
class UserBase(BaseModel):
    email: EmailStr

# Properties required via API on creation
class UserCreate(UserBase):
    password: str = Field(min_length=8, description="Password must be at least 8 characters long")

# Properties to return to the client (Notice we DO NOT include the password here)
class UserResponse(UserBase):
    id: str
    role: str
    is_active: bool
    created_at: datetime

    class Config:
        # Tells Pydantic to read data even if it is not a dict, but an ORM model.
        from_attributes = True