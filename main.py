
from fastapi import FastAPI, APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List

app = FastAPI(
    title="User Management CRUD API",
    version="1.0.0"
)

# --- СХЕМИ PYDANTIC ---
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    age: int = Field(..., ge=1, le=120)

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    age: int

    class Config:
        from_attributes = True

# --- РОУТЕР ТА ЕМУЛЯЦІЯ БАЗИ ДАНИХ ---
router = APIRouter(prefix="/users", tags=["Users"])
users_db = {}
current_id = 1

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    global current_id
    for u in users_db.values():
        if u["email"] == user.email:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = {
        "id": current_id,
        "username": user.username,
        "email": user.email,
        "age": user.age
    }
    users_db[current_id] = new_user
    current_id += 1
    return new_user

@router.get("/", response_model=List[UserResponse])
def get_users():
    return list(users_db.values())

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Welcome to User CRUD API. Go to /docs for Swagger UI."}