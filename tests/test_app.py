from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_home_loads():
    response = client.get("/")
    assert response.status_code == 200
    assert "Calculator" in response.text


def test_convert_endpoint():
    response = client.get("/convert", params={"value": 100, "unit": "c_to_f"})
    assert response.status_code == 200
    assert response.json()["result"] == 212.0
