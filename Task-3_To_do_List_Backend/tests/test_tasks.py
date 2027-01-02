
from fastapi.testclient import TestClient


def get_auth_headers(client, email="test@example.com"):

    client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": email,
            "password": "password123"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": email,
            "password": "password123"
        }
    )

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def test_create_task(client):

    headers = get_auth_headers(client)

    response = client.post(
        "/tasks/",
        json={
            "title": "Learn FastAPI",
            "description": "Complete To-Do project",
            "priority": "high",
            "category": "Learning"
        },
        headers=headers
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn FastAPI"
    assert response.json()["priority"] == "high"


def test_get_all_tasks(client):

    headers = get_auth_headers(client)

    client.post(
        "/tasks/",
        json={"title": "Task 1"},
        headers=headers
    )

    client.post(
        "/tasks/",
        json={"title": "Task 2"},
        headers=headers
    )

    response = client.get("/tasks/", headers=headers)

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_single_task(client):

    headers = get_auth_headers(client)

    create_response = client.post(
        "/tasks/",
        json={"title": "My Task"},
        headers=headers
    )

    task_id = create_response.json()["id"]

    response = client.get(
        f"/tasks/{task_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["title"] == "My Task"


def test_update_task(client):

    headers = get_auth_headers(client)

    create_response = client.post(
        "/tasks/",
        json={"title": "Old Title"},
        headers=headers
    )

    task_id = create_response.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "Updated Title",
            "is_completed": True
        },
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"
    assert response.json()["is_completed"] is True


def test_delete_task(client):

    headers = get_auth_headers(client)

    create_response = client.post(
        "/tasks/",
        json={"title": "Delete Me"},
        headers=headers
    )

    assert create_response.status_code == 201

    task_id = create_response.json()["id"]

    response = client.delete(
        f"/tasks/{task_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted successfully"

    get_response = client.get(
        f"/tasks/{task_id}",
        headers=headers
    )

    assert get_response.status_code == 404


def test_unauthorized_task_access(client):

    response = client.get("/tasks/")

    assert response.status_code == 401


def test_user_cannot_access_another_users_task(client):

    user1_headers = get_auth_headers(client)

    create_response = client.post(
        "/tasks/",
        json={"title": "Private Task"},
        headers=user1_headers
    )

    task_id = create_response.json()["id"]

    user2_headers = get_auth_headers(
        client,
        email="second@example.com"
    )

    response = client.get(
        f"/tasks/{task_id}",
        headers=user2_headers
    )

    assert response.status_code == 404
