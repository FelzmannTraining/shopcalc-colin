from decimal import Decimal

from shopcalc.export import als_text


def test_bon_enthaelt_endpreis():
    text = als_text([(Decimal("10.00"), 2)])
    assert "Endpreis:   20.00 EUR" in text
