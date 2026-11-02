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
    return GUTSCHEINE.get(code.strip().upper(), Decimal("0"))


def endpreis(positionen: list[tuple[Decimal, int]], gutschein: str | None = None) -> Decimal:
    """Endpreis nach Gutscheinrabatt."""
    summe = zwischensumme(positionen)
    rabatt = summe * gutschein_rabatt(gutschein)
    return runden(summe - rabatt)


STAMMKUNDEN_RABATT = Decimal("0.03")


def stammkunden_rabatt(betrag: Decimal, ist_stammkunde: bool) -> Decimal:
    """Stammkunden erhalten 3 % Rabatt auf den Betrag."""
    if not ist_stammkunde:
        return Decimal("0.00")
    return runden(betrag * STAMMKUNDEN_RABATT)


MENGENRABATT_AB = 10
MENGENRABATT = Decimal("0.05")


def mengenrabatt(preis: Decimal, menge: int) -> Decimal:
    """5 % Rabatt auf eine Position ab 10 Stück."""
    if menge < MENGENRABATT_AB:
        return Decimal("0.00")
    return runden(preis * menge * MENGENRABATT)
