# TaskFlow Backend

FastAPI backend with PostgreSQL and Docker.

## Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker

## Run with Docker

```bash
docker-compose up --build

API docs
http://0.0.0.0:8000/docs

Author
Mukhammad Iskandar uulu

# ▶️ 8. Запуск проекта через Docker

В корне проекта:

```bash
docker-compose up --build

backend running on http://localhost:8000

Swagger: http://localhost:8000/docs

docker exec -it taskflow_backend alembic upgrade head