from fastapi.testclient import TestClient


def test_users_list_returns_paginated_response(
    client: TestClient,
    owner_headers: dict[str, str],
    second_user: dict,
) -> None:
    response = client.get("/api/v1/users?page=1&size=1", headers=owner_headers)

    assert response.status_code == 200
    assert response.json()["total"] == 2
    assert response.json()["size"] == 1


def test_user_details_returns_existing_user(
    client: TestClient,
    owner_headers: dict[str, str],
    second_user: dict,
) -> None:
    response = client.get(f"/api/v1/users/{second_user['id']}", headers=owner_headers)

    assert response.status_code == 200
    assert response.json()["email"] == second_user["email"]
