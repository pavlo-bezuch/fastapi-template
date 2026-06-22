from fastapi import APIRouter, HTTPException, status
from typing import List
from app.schemas import UserCreate, UserUpdate, UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

# Емуляція бази даних у вигляді словника: {id: {дані_юзера}}
users_db = {}
current_id = 1

# 1. CREATE (POST) - Створення користувача
@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    global current_id
    # Перевіряємо, чи email вже зайнятий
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

# 2. READ ALL (GET) - Отримання всіх користувачів
@router.get("/", response_model=List[UserResponse])
def get_users():
    return list(users_db.values())

# 3. READ ONE (GET) - Отримання одного користувача за ID
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]

# 4. UPDATE (PUT) - Оновлення даних користувача
@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_data: UserUpdate):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    stored_user = users_db[user_id]
    
    # Оновлюємо лише ті поля, які передав користувач
    if user_data.username is not None:
        stored_user["username"] = user_data.username
    if user_data.email is not None:
        # Перевірка на унікальність пошти при зміні
        for uid, u in users_db.items():
            if u["email"] == user_data.email and uid != user_id:
                raise HTTPException(status_code=400, detail="Email already in use")
        stored_user["email"] = user_data.email
    if user_data.age is not None:
        stored_user["age"] = user_data.age

    users_db[user_id] = stored_user
    return stored_user

# 5. DELETE (DELETE) - Видалення користувача
@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    del users_db[user_id]
    return None