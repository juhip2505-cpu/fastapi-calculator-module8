from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_add_endpoint():
    response = client.post("/add", json={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"result": 15}


def test_subtract_endpoint():
    response = client.post("/subtract", json={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"result": 5}


def test_multiply_endpoint():
    response = client.post("/multiply", json={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"result": 50}


def test_divide_endpoint():
    response = client.post("/divide", json={"a": 10, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"result": 2}


def test_divide_by_zero_endpoint():
    response = client.post("/divide", json={"a": 10, "b": 0})

    assert response.status_code == 400