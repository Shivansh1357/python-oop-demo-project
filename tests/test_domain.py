import pytest

from app.domain.exceptions import ValidationError
from app.domain.models import Product


def test_product_validation_and_methods():
    p = Product(id="p1", name="Phone", price_cents=10000)
    assert p.price_rupees == 100.0
    p.apply_discount_percent(10)
    assert p.price_cents == 9000

    with pytest.raises(ValidationError):
        Product(id="", name="abc", price_cents=1)

    with pytest.raises(ValidationError):
        Product(id="p2", name="ab", price_cents=1)

    with pytest.raises(ValidationError):
        Product(id="p2", name="abc", price_cents=-1)


