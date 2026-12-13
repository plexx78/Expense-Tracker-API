from decimal import Decimal

import pytest
from fastapi.testclient import TestClient

from database.repositories import operation_repository
from main import app


@pytest.fixture
def client() -> TestClient:
    # Each test starts with an empty in-memory repository.
    operation_repository._operations.clear()
    operation_repository._next_id = 1

    with TestClient(app) as test_client:
        yield test_client

    operation_repository._operations.clear()
    operation_repository._next_id = 1


def sample_operation() -> dict[str, str]:
    return {
        "type": "expense",
        "amount": "2500.00",
        "category": "Продукты",
        "date": "2026-12-05",
        "description": "Покупка в магазине",
    }


def test_create_operation(client: TestClient) -> None:
    response = client.post("/operations", json=sample_operation())

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["type"] == "expense"
    assert Decimal(body["amount"]) == Decimal("2500.00")
    assert body["category"] == "Продукты"
    assert body["date"] == "2026-12-05"
    assert body["description"] == "Покупка в магазине"


def test_get_operations_returns_created_operations(client: TestClient) -> None:
    client.post("/operations", json=sample_operation())

    response = client.get("/operations")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["category"] == "Продукты"


def test_get_operation_by_id(client: TestClient) -> None:
    created = client.post("/operations", json=sample_operation()).json()

    response = client.get(f"/operations/{created['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == created["id"]
    assert response.json()["description"] == "Покупка в магазине"


def test_update_operation(client: TestClient) -> None:
    created = client.post("/operations", json=sample_operation()).json()

    response = client.patch(
        f"/operations/{created['id']}",
        json={"amount": "2700.00", "description": "Покупка продуктов"},
    )

    assert response.status_code == 200
    body = response.json()
    assert Decimal(body["amount"]) == Decimal("2700.00")
    assert body["description"] == "Покупка продуктов"
    assert body["category"] == "Продукты"


def test_delete_operation(client: TestClient) -> None:
    created = client.post("/operations", json=sample_operation()).json()

    response = client.delete(f"/operations/{created['id']}")

    assert response.status_code == 204
    assert client.get(f"/operations/{created['id']}").status_code == 404


@pytest.mark.parametrize(
    "method,path,payload",
    [
        ("get", "/operations/999", None),
        ("patch", "/operations/999", {"amount": "100.00"}),
        ("delete", "/operations/999", None),
    ],
)
def test_unknown_operation_returns_404(
    client: TestClient,
    method: str,
    path: str,
    payload: dict[str, str] | None,
) -> None:
    request = getattr(client, method)

    if payload is None:
        response = request(path)
    else:
        response = request(path, json=payload)

    assert response.status_code == 404


@pytest.mark.parametrize(
    "field,value",
    [
        ("amount", "0"),
        ("amount", "-10.00"),
        ("type", "purchase"),
        ("date", "not-a-date"),
    ],
)
def test_create_operation_rejects_invalid_data(
    client: TestClient,
    field: str,
    value: str,
) -> None:
    payload = sample_operation()
    payload[field] = value

    response = client.post("/operations", json=payload)

    assert response.status_code == 422
