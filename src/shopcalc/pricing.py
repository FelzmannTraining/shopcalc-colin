"""Preisberechnung mit Gutscheinen für den Demo-Shop."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")

GUTSCHEINE = {
    "WILLKOMMEN10": Decimal("0.10"),
    "SOMMER15": Decimal("0.15"),
}


def runden(betrag: Decimal) -> Decimal:
    """Rundet kaufmännisch auf ganze Cent."""
    return betrag.quantize(CENT, rounding=ROUND_HALF_UP)


def zwischensumme(positionen: list[tuple[Decimal, int]]) -> Decimal:
    """Summe aller Positionen aus (Einzelpreis, Menge)."""
    summe = sum((preis * menge for preis, menge in positionen), Decimal("0"))
    return runden(summe)


def gutschein_rabatt(code: str | None) -> Decimal:
    """Rabattsatz eines Gutscheincodes, 0 bei unbekanntem oder fehlendem Code."""
    if code is None:
        return Decimal("0")
    return GUTSCHEINE.get(code, Decimal("0"))


def endpreis(positionen: list[tuple[Decimal, int]], gutschein: str | None = None) -> Decimal:
    """Endpreis nach Gutscheinrabatt."""
    summe = zwischensumme(positionen)
    rabatt = summe * gutschein_rabatt(gutschein)
    return summe - rabatt


VERSANDKOSTEN = Decimal("4.90")
VERSANDFREI_AB = Decimal("50.00")


def versandkosten(warenwert: Decimal) -> Decimal:
    """Versandkosten: ab 50 EUR Warenwert versandkostenfrei."""
    if warenwert >= VERSANDFREI_AB:
        return Decimal("0.00")
    return VERSANDKOSTEN
