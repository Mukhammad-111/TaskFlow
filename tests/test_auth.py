import pytest


def test_register_success(client):
    result = client.post("/auth/register",
                json={"email":"user@example.com",
                      "password": "12345678",
                      "name": "smm"}
                )
    assert result.status_code == 200
    data = result.json()
    assert data["email"] == "user@example.com"
    assert data["name"] == "smm"