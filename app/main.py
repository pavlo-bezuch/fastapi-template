from fastapi import FastAPI
from app.routers import users

app = FastAPI(
    title="User Management CRUD API",
    version="1.0.0"
)

# Підключаємо наш модуль роутера користувачів
app.include_router(users.router)

@app.get("/")
def root():
    return {"message": "Welcome to User CRUD API. Go to /docs for Swagger UI."}