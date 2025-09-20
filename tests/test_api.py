from fastapi.testclient import TestClient

from app.main import create_app


def make_client() -> TestClient:
    app = create_app()
    return TestClient(app)


def test_health():
    client = make_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_crud_flow():
    client = make_client()

    # create
    payload = {"id": "p1", "name": "Mouse", "price_cents": 2500, "currency": "INR"}
    r = client.post("/api/products/", json=payload)
    assert r.status_code == 201, r.text
    assert r.json()["id"] == "p1"

    # get
    r = client.get("/api/products/p1")
    assert r.status_code == 200
    assert r.json()["name"] == "Mouse"

    # list
    r = client.get("/api/products/")
    assert r.status_code == 200
    assert len(r.json()) == 1

    # update
    r = client.patch("/api/products/p1", json={"name": "Mouse Pro", "price_cents": 3000})
    assert r.status_code == 200
    assert r.json()["name"] == "Mouse Pro"
    assert r.json()["price_cents"] == 3000

    # delete
    r = client.delete("/api/products/p1")
    assert r.status_code == 204

    # get not found
    r = client.get("/api/products/p1")
    assert r.status_code == 404


