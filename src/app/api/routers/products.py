from __future__ import annotations

from typing import Iterable

from fastapi import APIRouter, Depends, Response

from app.core.deps import get_product_service
from app.services.product_service import ProductService
from app.api.schemas.products import ProductCreate, ProductOut, ProductUpdate


router = APIRouter(prefix="/products", tags=["products"])


@router.post("/", response_model=ProductOut, status_code=201)
def create_product(payload: ProductCreate, service: ProductService = Depends(get_product_service)) -> ProductOut:
    p = service.create(id=payload.id, name=payload.name, price_cents=payload.price_cents, currency=payload.currency, description=payload.description)
    return ProductOut.model_validate(p)


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: str, service: ProductService = Depends(get_product_service)) -> ProductOut:
    p = service.get(product_id)
    return ProductOut.model_validate(p)


@router.get("/", response_model=list[ProductOut])
def list_products(service: ProductService = Depends(get_product_service)) -> Iterable[ProductOut]:
    return [ProductOut.model_validate(p) for p in service.list()]


@router.patch("/{product_id}", response_model=ProductOut)
def update_product(product_id: str, payload: ProductUpdate, service: ProductService = Depends(get_product_service)) -> ProductOut:
    p = service.update(product_id, name=payload.name, price_cents=payload.price_cents, currency=payload.currency, description=payload.description)
    return ProductOut.model_validate(p)


@router.delete("/{product_id}", status_code=204, response_class=Response)
def delete_product(product_id: str, service: ProductService = Depends(get_product_service)) -> Response:
    service.remove(product_id)
    return Response(status_code=204)


