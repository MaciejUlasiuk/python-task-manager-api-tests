from collections.abc import Generator
import os
from pathlib import Path
import sys

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

PROJECT_ONE_ROOT = Path(__file__).resolve().parents[2] / "project_1_task_manager_api"
if str(PROJECT_ONE_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ONE_ROOT))

os.environ["DATABASE_URL"] = "sqlite://"

from app.db.session import get_db
from app.main import app
from app.models.base import Base

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db() -> Generator[Session, None, None]:
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def reset_database() -> Generator[None, None, None]:
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture()
def client() -> TestClient:
    return TestClient(app)


@pytest.fixture()
def owner_tokens(client: TestClient) -> dict[str, str]:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "owner@example.com",
            "full_name": "Owner User",
            "password": "password123",
        },
    )
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "owner@example.com", "password": "password123"},
    )
    return response.json()


@pytest.fixture()
def owner_headers(owner_tokens: dict[str, str]) -> dict[str, str]:
    return {"Authorization": f"Bearer {owner_tokens['access_token']}"}


@pytest.fixture()
def second_user(client: TestClient) -> dict:
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "second@example.com",
            "full_name": "Second User",
            "password": "password123",
        },
    )
    return response.json()


@pytest.fixture()
def second_headers(client: TestClient, second_user: dict) -> dict[str, str]:
    response = client.post(
        "/api/v1/auth/login",
        json={"email": second_user["email"], "password": "password123"},
    )
    return {"Authorization": f"Bearer {response.json()['access_token']}"}
