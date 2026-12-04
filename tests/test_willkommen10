from decimal import Decimal

from shopcalc.pricing import endpreis


def test_willkommen10_auf_50_euro():
    assert endpreis([(Decimal("50.00"), 1)], "WILLKOMMEN10") == Decimal("45.00")
