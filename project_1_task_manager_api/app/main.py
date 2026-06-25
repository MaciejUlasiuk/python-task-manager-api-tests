from fastapi import FastAPI

from app.db.session import engine
from app.models.base import Base
from app.routers import auth, tasks, users

app = FastAPI(
    title="Task Manager API",
    version="1.0.0",
    description=(
        "API do rejestracji, logowania i zarzadzania taskami z przypisaniem "
        "uzytkownikow oraz paginacja wynikow."
    ),
    openapi_tags=[
        {"name": "auth", "description": "Operacje autoryzacyjne"},
        {"name": "users", "description": "Lista i podglad uzytkownikow"},
        {"name": "tasks", "description": "Operacje na taskach"},
    ],
)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.get("/", tags=["health"])
def root() -> dict[str, str]:
    return {"message": "Task Manager API is running"}


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tasks.router)

