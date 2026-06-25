from fastapi.testclient import TestClient


def test_create_task(client: TestClient, auth_headers: dict[str, str]) -> None:
    response = client.post(
        "/api/v1/tasks",
        json={"title": "Write docs", "description": "Add project documentation"},
        headers=auth_headers,
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Write docs"
    assert data["status"] == "todo"


def test_list_tasks_returns_pagination(client: TestClient, auth_headers: dict[str, str]) -> None:
    for index in range(3):
        client.post(
            "/api/v1/tasks",
            json={"title": f"Task {index + 1}"},
            headers=auth_headers,
        )

    response = client.get("/api/v1/tasks?page=1&size=2", headers=auth_headers)

    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 3
    assert data["page"] == 1
    assert data["size"] == 2
    assert len(data["items"]) == 2


def test_owner_can_assign_task(client: TestClient, auth_headers: dict[str, str]) -> None:
    user_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "assignee@example.com",
            "full_name": "Assignee User",
            "password": "password123",
        },
    )
    task_response = client.post(
        "/api/v1/tasks",
        json={"title": "Prepare release"},
        headers=auth_headers,
    )

    response = client.post(
        f"/api/v1/tasks/{task_response.json()['id']}/assign",
        json={"assignee_id": user_response.json()["id"]},
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["assignee_id"] == user_response.json()["id"]


def test_assignee_can_read_assigned_task(
    client: TestClient,
    auth_headers: dict[str, str],
) -> None:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "assignee@example.com",
            "full_name": "Assignee User",
            "password": "password123",
        },
    )
    assignee_login = client.post(
        "/api/v1/auth/login",
        json={"email": "assignee@example.com", "password": "password123"},
    )
    owner_task = client.post(
        "/api/v1/tasks",
        json={"title": "Check backlog"},
        headers=auth_headers,
    ).json()
    client.post(
        f"/api/v1/tasks/{owner_task['id']}/assign",
        json={"assignee_id": 2},
        headers=auth_headers,
    )

    response = client.get(
        f"/api/v1/tasks/{owner_task['id']}",
        headers={"Authorization": f"Bearer {assignee_login.json()['access_token']}"},
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Check backlog"


def test_non_owner_cannot_delete_task(
    client: TestClient,
    auth_headers: dict[str, str],
) -> None:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "assignee@example.com",
            "full_name": "Assignee User",
            "password": "password123",
        },
    )
    assignee_login = client.post(
        "/api/v1/auth/login",
        json={"email": "assignee@example.com", "password": "password123"},
    )
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Close sprint"},
        headers=auth_headers,
    ).json()["id"]

    response = client.delete(
        f"/api/v1/tasks/{task_id}",
        headers={"Authorization": f"Bearer {assignee_login.json()['access_token']}"},
    )

    assert response.status_code == 404

