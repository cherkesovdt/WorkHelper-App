# WorkHelper Full-Stack App

Это полноценное мини-приложение для Telegram, созданное с использованием современного стека.

## Стек технологий

- **Frontend**: Vue 3 (Pinia, Tailwind CSS)
- **Backend**: Python (FastAPI)
- **Database**: PostgreSQL
- **Web Server**: Nginx

## Структура проекта

- `frontend/`: Исходный код Vue.js приложения.
- `backend/`: Код сервера на FastAPI.
- `db/`: SQL-скрипт для базы данных.
- `nginx/`: Конфигурация Nginx.

## Установка и запуск

### 1. Настройка базы данных

Установите PostgreSQL и выполните скрипт `db/init_db.sql` для создания таблиц.

```bash
psql -U your_user -d your_db -f db/init_db.sql