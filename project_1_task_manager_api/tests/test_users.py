from fastapi.testclient import TestClient


def test_list_users_requires_auth(client: TestClient) -> None:
    response = client.get("/api/v1/users")

    assert response.status_code == 401


def test_list_users_returns_paginated_data(
    client: TestClient,
    auth_headers: dict[str, str],
) -> None:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "second@example.com",
            "full_name": "Second User",
            "password": "password123",
        },
    )
    response = client.get("/api/v1/users?page=1&size=1", headers=auth_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 2
    assert data["size"] == 1
    assert len(data["items"]) == 1
