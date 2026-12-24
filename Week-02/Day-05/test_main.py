from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_get_employees():
    response = client.get("/employees")
    assert response.status_code == 200


def test_invalid_employee():
    response = client.post(
        "/employees",
        json={
            "employee_name": "A",
            "email": "invalid-email",
            "salary": -1000,
            "department_id": 1
        }
    )

    assert response.status_code == 422


def test_employee_not_found():
    response = client.get("/employees/999999")
    assert response.status_code == 404
