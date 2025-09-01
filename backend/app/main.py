# main.py
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import tasks, users, telegram
from .database import engine, Base
import asyncio
from .telegram_bot import setup_bot

# Создание таблиц при запуске
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене замените на домен вашего фронтенда
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключение роутов
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
app.include_router(telegram.router, prefix="/telegram", tags=["telegram"])

@app.on_event("startup")
async def startup_event():
    # Запуск Telegram бота в фоновом режиме
    asyncio.create_task(setup_bot())
