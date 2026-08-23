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

    return response.json()["access_token"]

def test_create_expense():
    token = get_token()

    response = client.post(
        "/expenses/",
        json={
            "title": "Test Expense",
            "amount": 500,
            "description": "Testing expenses"
        },
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Test Expense"

def test_get_expenses():
    token = get_token()

    response = client.get(
        "/expenses/",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_expense_crud():
    token = get_token()

    headers = {
        "Authorization": f"Bearer {token}"
    }

    create_response = client.post(
        "/expenses/",
        json={
            "title": "CRUD Expense",
            "amount": 1000,
            "description": "CRUD testing"
        },
        headers=headers
    )

    assert create_response.status_code == 200

    expense_id = create_response.json()["id"]

    get_response = client.get(
        f"/expenses/{expense_id}",
        headers=headers
    )

    assert get_response.status_code == 200

    update_response = client.put(
        f"/expenses/{expense_id}",
        json={
            "title": "Updated Expense",
            "amount": 1200,
            "description": "Updated"
        },
        headers=headers
    )

    assert update_response.status_code == 200

    delete_response = client.delete(
        f"/expenses/{expense_id}",
        headers=headers
    )

    assert delete_response.status_code == 200