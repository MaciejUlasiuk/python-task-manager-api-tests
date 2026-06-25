from fastapi.testclient import TestClient


def test_register_creates_user(client: TestClient) -> None:
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "anna@example.com",
            "full_name": "Anna Kowalska",
            "password": "password123",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "anna@example.com"


def test_register_rejects_duplicate_email(client: TestClient) -> None:
    payload = {
        "email": "anna@example.com",
        "full_name": "Anna Kowalska",
        "password": "password123",
    }
    client.post("/api/v1/auth/register", json=payload)
    response = client.post("/api/v1/auth/register", json=payload)

    assert response.status_code == 409


def test_login_returns_token_pair(client: TestClient, owner_tokens: dict[str, str]) -> None:
    assert owner_tokens["access_token"]
    assert owner_tokens["refresh_token"]


def test_login_rejects_wrong_password(client: TestClient, second_user: dict) -> None:
    response = client.post(
        "/api/v1/auth/login",
        json={"email": second_user["email"], "password": "wrong-password"},
    )

    assert response.status_code == 401


def test_refresh_returns_rotated_refresh_token(
    client: TestClient,
    owner_tokens: dict[str, str],
) -> None:
    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": owner_tokens["refresh_token"]},
    )

    assert response.status_code == 200
    assert response.json()["refresh_token"] != owner_tokens["refresh_token"]


def test_refresh_rejects_access_token(
    client: TestClient,
    owner_tokens: dict[str, str],
) -> None:
    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": owner_tokens["access_token"]},
    )

    assert response.status_code == 401
