from __future__ import annotations

from typing import Iterable

from app.domain.exceptions import NotFoundError, ValidationError
from app.domain.models import Product
from app.domain.ports import ProductRepository


class ProductService:
    def __init__(self, repo: ProductRepository) -> None:
        self._repo = repo

    def create(self, *, id: str, name: str, price_cents: int, currency: str = "INR", description: str | None = None) -> Product:
        if self._repo.get(id):
            raise ValidationError("Product with id already exists")
        product = Product(id=id, name=name, price_cents=price_cents, currency=currency, description=description)
        self._repo.add(product)
        return product

    def get(self, product_id: str) -> Product:
        product = self._repo.get(product_id)
        if not product:
            raise NotFoundError("Product not found")
        return product

    def list(self) -> Iterable[Product]:
        return self._repo.list()

    def update(self, product_id: str, *, name: str | None = None, price_cents: int | None = None, currency: str | None = None, description: str | None = None) -> Product:
        product = self.get(product_id)
        if name is not None:
            if len(name) < 3:
                raise ValidationError("name too short")
            product.name = name
        if price_cents is not None:
            if price_cents < 0:
                raise ValidationError("price must be >= 0")
            product.price_cents = price_cents
        if currency is not None:
            product.currency = currency
        if description is not None:
            product.description = description
        product._validate()
        self._repo.update(product)
        return product

    def remove(self, product_id: str) -> None:
        _ = self.get(product_id)
        self._repo.remove(product_id)


