from fastapi import FastAPI, Request

from app.infra.memory.product_repository import InMemoryProductRepository
from app.services.product_service import ProductService


def init_dependencies(app: FastAPI) -> None:
    repo = InMemoryProductRepository()
    service = ProductService(repo)
    app.state.product_repo = repo
    app.state.product_service = service


def get_product_service(request: Request) -> ProductService:
    return request.app.state.product_service  # type: ignore[attr-defined]


