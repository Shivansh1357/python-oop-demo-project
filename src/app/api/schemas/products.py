from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field, field_validator
from pydantic.config import ConfigDict


class ProductBase(BaseModel):
    name: str = Field(min_length=3)
    price_cents: int = Field(ge=0)
    currency: str = Field(default="INR")
    description: Optional[str] = None

    @field_validator("currency")
    @classmethod
    def check_currency(cls, v: str) -> str:
        if v not in {"INR", "USD", "EUR"}:
            raise ValueError("Unsupported currency")
        return v


class ProductCreate(ProductBase):
    id: str = Field(min_length=1)


class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3)
    price_cents: int | None = Field(default=None, ge=0)
    currency: str | None = None
    description: str | None = None


class ProductOut(ProductBase):
    id: str

    model_config = ConfigDict(from_attributes=True)


