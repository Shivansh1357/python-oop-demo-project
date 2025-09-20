from dataclasses import dataclass
from typing import Optional

from app.domain.exceptions import ValidationError


@dataclass(slots=True, kw_only=True)
class Product:
    id: str
    name: str
    price_cents: int
    currency: str = "INR"
    description: Optional[str] = None

    def __post_init__(self) -> None:
        self._validate()

    def _validate(self) -> None:
        if not self.id:
            raise ValidationError("Product.id must be non-empty")
        if not self.name or len(self.name) < 3:
            raise ValidationError("Product.name must be at least 3 characters")
        if self.price_cents < 0:
            raise ValidationError("Product.price_cents must be >= 0")
        if self.currency not in {"INR", "USD", "EUR"}:
            raise ValidationError("Unsupported currency")

    @property
    def price_rupees(self) -> float:
        return self.price_cents / 100.0

    def apply_discount_percent(self, percent: float) -> None:
        if percent <= 0 or percent >= 100:
            raise ValidationError("Discount percent must be between 0 and 100")
        new_price = int(round(self.price_cents * (1 - percent / 100.0)))
        self.price_cents = max(new_price, 0)


