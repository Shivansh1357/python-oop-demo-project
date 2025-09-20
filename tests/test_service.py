import pytest

from app.domain.exceptions import NotFoundError, ValidationError
from app.infra.memory.product_repository import InMemoryProductRepository
from app.services.product_service import ProductService


def make_service() -> ProductService:
    return ProductService(InMemoryProductRepository())


def test_create_and_get():
    svc = make_service()
    svc.create(id="p1", name="Laptop", price_cents=150000)
    got = svc.get("p1")
    assert got.name == "Laptop"


def test_create_duplicate():
    svc = make_service()
    svc.create(id="p1", name="Laptop", price_cents=150000)
    with pytest.raises(ValidationError):
        svc.create(id="p1", name="Laptop 2", price_cents=200000)


def test_update_and_remove():
    svc = make_service()
    svc.create(id="p1", name="Laptop", price_cents=150000)
    updated = svc.update("p1", name="Laptop Pro", price_cents=175000)
    assert updated.name == "Laptop Pro"
    assert updated.price_cents == 175000
    svc.remove("p1")
    with pytest.raises(NotFoundError):
        svc.get("p1")


