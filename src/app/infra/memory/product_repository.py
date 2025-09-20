from __future__ import annotations

from typing import Dict, Iterable

from app.domain.models import Product
from app.domain.ports import ProductRepository


class InMemoryProductRepository(ProductRepository):
    def __init__(self) -> None:
        self._items: Dict[str, Product] = {}

    def add(self, product: Product) -> None:
        self._items[product.id] = product

    def get(self, product_id: str) -> Product | None:
        return self._items.get(product_id)

    def list(self) -> Iterable[Product]:
        return list(self._items.values())

    def update(self, product: Product) -> None:
        self._items[product.id] = product

    def remove(self, product_id: str) -> None:
        self._items.pop(product_id, None)


