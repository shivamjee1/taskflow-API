from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def get_token():
    response = client.post(
        "/auth/login",
        data={
            "username": "testuser@example.com",
            "password": "Test1234"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]

def test_get_categories():
    token = get_token()

    response = client.get(
        "/categories/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

def test_create_category():
    token = get_token()

    response = client.post(
        "/categories/",
        json={
            "name": "Test Category"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200