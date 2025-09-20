from abc import ABC, abstractmethod
from typing import Iterable, Protocol

from app.domain.models import Product


class ProductRepository(Protocol):
    def add(self, product: Product) -> None: ...
    def get(self, product_id: str) -> Product | None: ...
    def list(self) -> Iterable[Product]: ...
    def update(self, product: Product) -> None: ...
    def remove(self, product_id: str) -> None: ...


class UnitOfWork(ABC):
    @abstractmethod
    def __enter__(self) -> "UnitOfWork":
        raise NotImplementedError

    @abstractmethod
    def __exit__(self, exc_type, exc, tb) -> None:  # type: ignore[override]
        raise NotImplementedError

    @property
    @abstractmethod
    def products(self) -> ProductRepository:
        raise NotImplementedError


