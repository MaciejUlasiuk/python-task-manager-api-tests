from fastapi.testclient import TestClient


def test_create_task_returns_201(client: TestClient, owner_headers: dict[str, str]) -> None:
    response = client.post(
        "/api/v1/tasks",
        json={"title": "Write tests", "description": "API smoke suite"},
        headers=owner_headers,
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Write tests"


def test_owner_can_read_created_task(client: TestClient, owner_headers: dict[str, str]) -> None:
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Refactor routes"},
        headers=owner_headers,
    ).json()["id"]
    response = client.get(f"/api/v1/tasks/{task_id}", headers=owner_headers)

    assert response.status_code == 200
    assert response.json()["id"] == task_id


def test_owner_can_update_task_status(client: TestClient, owner_headers: dict[str, str]) -> None:
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Deploy app"},
        headers=owner_headers,
    ).json()["id"]
    response = client.patch(
        f"/api/v1/tasks/{task_id}",
        json={"status": "done"},
        headers=owner_headers,
    )

    assert response.status_code == 200
    assert response.json()["status"] == "done"


def test_owner_can_assign_task(
    client: TestClient,
    owner_headers: dict[str, str],
    second_user: dict,
) -> None:
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Review pull request"},
        headers=owner_headers,
    ).json()["id"]
    response = client.post(
        f"/api/v1/tasks/{task_id}/assign",
        json={"assignee_id": second_user["id"]},
        headers=owner_headers,
    )

    assert response.status_code == 200
    assert response.json()["assignee_id"] == second_user["id"]


def test_assignee_can_read_assigned_task(
    client: TestClient,
    owner_headers: dict[str, str],
    second_user: dict,
    second_headers: dict[str, str],
) -> None:
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Create release notes"},
        headers=owner_headers,
    ).json()["id"]
    client.post(
        f"/api/v1/tasks/{task_id}/assign",
        json={"assignee_id": second_user["id"]},
        headers=owner_headers,
    )
    response = client.get(f"/api/v1/tasks/{task_id}", headers=second_headers)

    assert response.status_code == 200


def test_non_assigned_user_cannot_read_task(
    client: TestClient,
    owner_headers: dict[str, str],
    second_headers: dict[str, str],
) -> None:
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Private task"},
        headers=owner_headers,
    ).json()["id"]
    response = client.get(f"/api/v1/tasks/{task_id}", headers=second_headers)

    assert response.status_code == 404


def test_non_owner_cannot_update_task(
    client: TestClient,
    owner_headers: dict[str, str],
    second_headers: dict[str, str],
) -> None:
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Owner only edit"},
        headers=owner_headers,
    ).json()["id"]
    response = client.patch(
        f"/api/v1/tasks/{task_id}",
        json={"title": "Changed"},
        headers=second_headers,
    )

    assert response.status_code == 404


def test_non_owner_cannot_delete_task(
    client: TestClient,
    owner_headers: dict[str, str],
    second_headers: dict[str, str],
) -> None:
    task_id = client.post(
        "/api/v1/tasks",
        json={"title": "Delete protection"},
        headers=owner_headers,
    ).json()["id"]
    response = client.delete(f"/api/v1/tasks/{task_id}", headers=second_headers)

    assert response.status_code == 404


def test_task_list_returns_pagination(client: TestClient, owner_headers: dict[str, str]) -> None:
    for index in range(3):
        client.post(
            "/api/v1/tasks",
            json={"title": f"Task {index}"},
            headers=owner_headers,
        )

    response = client.get("/api/v1/tasks?page=2&size=2", headers=owner_headers)

    assert response.status_code == 200
    assert response.json()["page"] == 2
    assert response.json()["total"] == 3
    assert len(response.json()["items"]) == 1


def test_task_list_can_filter_by_status(client: TestClient, owner_headers: dict[str, str]) -> None:
    client.post(
        "/api/v1/tasks",
        json={"title": "Todo item", "status": "todo"},
        headers=owner_headers,
    )
    client.post(
        "/api/v1/tasks",
        json={"title": "Done item", "status": "done"},
        headers=owner_headers,
    )
    response = client.get("/api/v1/tasks?status=done", headers=owner_headers)

    assert response.status_code == 200
    assert response.json()["total"] == 1
    assert response.json()["items"][0]["status"] == "done"
