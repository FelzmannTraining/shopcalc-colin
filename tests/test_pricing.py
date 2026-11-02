from decimal import Decimal

from shopcalc.pricing import endpreis, gutschein_rabatt, runden, zwischensumme


def test_runden_kaufmaennisch():
    assert runden(Decimal("1.005")) == Decimal("1.01")
    assert runden(Decimal("1.004")) == Decimal("1.00")


def test_zwischensumme():
    positionen = [(Decimal("2.50"), 2), (Decimal("10.00"), 1)]
    assert zwischensumme(positionen) == Decimal("15.00")


def test_leerer_warenkorb():
    assert zwischensumme([]) == Decimal("0.00")


def test_unbekannter_gutschein():
    assert gutschein_rabatt("GIBTSNICHT") == Decimal("0")


def test_kein_gutschein():
    assert gutschein_rabatt(None) == Decimal("0")


def test_endpreis_mit_willkommen10():
    positionen = [(Decimal("50.00"), 1)]
    assert endpreis(positionen, "WILLKOMMEN10") == Decimal("45.00")


def test_endpreis_mit_sommer15():
    positionen = [(Decimal("20.00"), 2)]
    assert endpreis(positionen, "SOMMER15") == Decimal("34.00")


def test_endpreis_wird_auf_cent_gerundet():
    positionen = [(Decimal("19.99"), 1)]
    assert endpreis(positionen, "WILLKOMMEN10") == Decimal("17.99")
