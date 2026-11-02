from decimal import Decimal

from shopcalc.pricing import gutschein_rabatt


def test_gutschein_ignoriert_gross_kleinschreibung():
    assert gutschein_rabatt("willkommen10") == Decimal("0.10")


def test_gutschein_ignoriert_leerzeichen():
    assert gutschein_rabatt(" WILLKOMMEN10 ") == Decimal("0.10")
