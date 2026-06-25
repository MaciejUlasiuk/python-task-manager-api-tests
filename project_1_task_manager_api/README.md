# Task Manager API

A REST API for managing tasks, users and task assignments. It uses FastAPI, SQLAlchemy, PostgreSQL and JWT-based authentication.

## Features

- user registration and login
- access tokens and refresh tokens
- task CRUD
- assigning tasks to users
- paginated task lists
- OpenAPI documentation
- Docker Compose setup with PostgreSQL
- basic API tests

## Requirements

- Python 3.12+
- Docker and Docker Compose for the containerized setup

## Local Setup

```bash
pip install -r requirements.txt
```

Set the environment variables:

```powershell
$env:DATABASE_URL="postgresql+psycopg2://task_user:task_password@localhost:5432/task_manager"
$env:SECRET_KEY="change-me"
```

Run the API:

```bash
uvicorn app.main:app --reload
```

## Docker Setup

```bash
docker compose up --build
```

The API will be available at:

```text
http://localhost:8000
```

Swagger UI:

```text
http://localhost:8000/docs
```

If port `8000` is already in use:

```powershell
$env:API_PORT=8001
docker compose up --build
```

Then use:

```text
http://localhost:8001/docs
```

PostgreSQL data is stored in a Docker volume. The API waits for the database healthcheck before starting.

## Main Endpoints

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/auth/refresh`
- `GET /api/v1/auth/me`
- `GET /api/v1/users`
- `POST /api/v1/tasks`
- `GET /api/v1/tasks`
- `GET /api/v1/tasks/{task_id}`
- `PATCH /api/v1/tasks/{task_id}`
- `DELETE /api/v1/tasks/{task_id}`
- `POST /api/v1/tasks/{task_id}/assign`

## Tests

```bash
pytest -q
```

## API Docs

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`
