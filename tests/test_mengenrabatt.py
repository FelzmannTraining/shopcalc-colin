from decimal import Decimal

from shopcalc.pricing import mengenrabatt


def test_unter_zehn_stueck_kein_rabatt():
    assert mengenrabatt(Decimal("2.00"), 9) == Decimal("0.00")


def test_ab_zehn_stueck_fuenf_prozent():
    assert mengenrabatt(Decimal("2.00"), 10) == Decimal("1.00")
