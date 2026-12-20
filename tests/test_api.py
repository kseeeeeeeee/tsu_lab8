import pytest
from fastapi.testclient import TestClient

from tsu_lab8.api.app import app


client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Calculator API is running"}


@pytest.mark.parametrize(
    ("operation", "a", "b", "expected"),
    [
        ("+", 10, 5, 15),
        ("-", 10, 5, 5),
        ("*", 10, 5, 50),
        ("/", 10, 5, 2),
        ("/", 7, 2, 3.5),
    ],
)
def test_calculate(operation, a, b, expected):
    response = client.post(
        "/calculate",
        json={"operation": operation, "a": a, "b": b},
    )

    assert response.status_code == 200
    assert response.json() == {"result": expected}


def test_division_by_zero():
    response = client.post(
        "/calculate",
        json={"operation": "/", "a": 10, "b": 0},
    )

    assert response.status_code == 400
    assert response.json() == {"detail": "Division by zero"}


def test_unknown_operation():
    response = client.post(
        "/calculate",
        json={"operation": "%", "a": 10, "b": 5},
    )

    assert response.status_code == 400
    assert response.json() == {"detail": "Unknown operation"}


def test_invalid_input_type():
    response = client.post(
        "/calculate",
        json={"operation": "+", "a": "ten", "b": 5},
    )

    assert response.status_code == 422
