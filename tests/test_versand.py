from decimal import Decimal

from shopcalc.pricing import versandkosten


def test_unter_grenze_kostet_versand():
    assert versandkosten(Decimal("49.99")) == Decimal("4.90")


def test_ueber_grenze_versandkostenfrei():
    assert versandkosten(Decimal("80.00")) == Decimal("0.00")
