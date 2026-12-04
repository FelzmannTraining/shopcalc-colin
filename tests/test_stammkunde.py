from decimal import Decimal


from shopcalc.pricing import stammkunden_rabatt


def test_stammkunde_bekommt_drei_prozent():
    assert stammkunden_rabatt(Decimal("100.00"), True) == Decimal("3.00")


def test_neukunde_bekommt_nichts():
    assert stammkunden_rabatt(Decimal("100.00"), False) == Decimal("0.00")


def test_rabatt_wird_kaufmaennisch_gerundet():
    assert stammkunden_rabatt(Decimal("19.99"), True) == Decimal("0.60")
