from app.prices import with_tax


def test_with_tax_uses_the_discount():
    assert with_tax([{"price": 10, "qty": 2}], 0.5, 0.1) == 27
