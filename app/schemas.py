from pydantic import BaseModel, EmailStr, Field
from typing import Optional

# Схема для створення користувача (те, що надходить від клієнта)
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    age: int = Field(..., ge=1, le=120)

# Схема для оновлення користувача (всі поля необов'язкові)
class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=1, le=120)

# Схема для відображення користувача (те, що повертає API)
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    age: int

    class Config:
        from_attributes = True