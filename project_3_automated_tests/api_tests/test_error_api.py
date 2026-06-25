from fastapi.testclient import TestClient


def test_users_endpoint_requires_token(client: TestClient) -> None:
    response = client.get("/api/v1/users")

    assert response.status_code == 401


def test_invalid_bearer_token_returns_401(client: TestClient) -> None:
    response = client.get(
        "/api/v1/tasks",
        headers={"Authorization": "Bearer invalid-token"},
    )

    assert response.status_code == 401


def test_refresh_rejects_revoked_token(client: TestClient, owner_tokens: dict[str, str]) -> None:
    client.post("/api/v1/auth/refresh", json={"refresh_token": owner_tokens["refresh_token"]})
    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": owner_tokens["refresh_token"]},
    )

    assert response.status_code == 401


def test_assign_missing_user_returns_404(client: TestClient, owner_headers: dict[str, str]) -> None:
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Prepare notes"},
        headers=owner_headers,
    ).json()["id"]
    response = client.post(
        f"/api/v1/tasks/{task_id}/assign",
        json={"assignee_id": 999},
        headers=owner_headers,
    )

    assert response.status_code == 404


def test_page_size_over_limit_returns_422(client: TestClient, owner_headers: dict[str, str]) -> None:
    response = client.get("/api/v1/tasks?size=101", headers=owner_headers)

    assert response.status_code == 422


def test_empty_title_returns_422(client: TestClient, owner_headers: dict[str, str]) -> None:
    response = client.post(
        "/api/v1/tasks",
        json={"title": "   "},
        headers=owner_headers,
    )

    assert response.status_code == 422
