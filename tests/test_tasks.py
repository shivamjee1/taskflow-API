from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_task_authenticated():
    # Login
    login_response = client.post(
        "/auth/login",
        data={
            "username": "testuser@example.com",
            "password": "Test1234"
        }
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    # Create task using JWT
    response = client.post(
        "/tasks/",
        json={
            "title": "Test Task",
            "description": "Testing JWT protected task creation",
            "priority": "high"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Test Task"

def test_create_task_without_token():
    response = client.post(
        "/tasks/",
        json={
            "title": "Unauthorized Task",
            "description": "This should fail",
            "priority": "low"
        }
    )

    assert response.status_code == 401


def test_get_tasks_authenticated():
    login_response = client.post(
        "/auth/login",
        data={
            "username": "testuser@example.com",
            "password": "Test1234"
        }
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/tasks/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_task_authenticated():
    login_response = client.post(
        "/auth/login",
        data={
            "username": "testuser@example.com",
            "password": "Test1234"
        }
    )

    token = login_response.json()["access_token"]

    create_response = client.post(
        "/tasks/",
        json={
            "title": "Task for GET test",
            "description": "Testing GET",
            "priority": "medium"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    task_id = create_response.json()["id"]

    response = client.get(
        f"/tasks/{task_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["id"] == task_id

def test_update_task():
    login_response = client.post(
        "/auth/login",
        data={
            "username": "testuser@example.com",
            "password": "Test1234"
        }
    )

    token = login_response.json()["access_token"]

    create_response = client.post(
        "/tasks/",
        json={
            "title": "Old title",
            "description": "Old description",
            "priority": "low"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    task_id = create_response.json()["id"]

    response = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "Updated title",
            "description": "Updated description",
            "priority": "high"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated title"


def test_delete_task():
    login_response = client.post(
        "/auth/login",
        data={
            "username": "testuser@example.com",
            "password": "Test1234"
        }
    )

    token = login_response.json()["access_token"]

    create_response = client.post(
        "/tasks/",
        json={
            "title": "Task to delete",
            "description": "Delete test",
            "priority": "low"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    task_id = create_response.json()["id"]

    response = client.delete(
        f"/tasks/{task_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200