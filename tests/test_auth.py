from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)

def test_register_user():
    response = client.post(
        "/auth/register",
        json={
            "username": "testuser_new",
            "email": "testuser_new@example.com",
            "password": "TestNew1234"
            
        }
    )

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.json())

    assert response.status_code == 200



def test_login_user():
    response = client.post(
        "/auth/login",
        data={
            "username": "testuser@example.com",
            "password": "Test1234"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"