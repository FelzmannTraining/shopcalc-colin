from decimal import Decimal

from shopcalc.pricing import endpreis


def test_endpreis_mit_treue5():
    positionen = [(Decimal("100.00"), 1)]
    assert endpreis(positionen, "TREUE5") == Decimal("95.00")
