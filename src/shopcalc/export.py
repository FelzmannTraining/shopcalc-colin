"""Kassenbon als Text."""

from decimal import Decimal

from shopcalc.pricing import endpreis, zwischensumme


def als_text(positionen: list[tuple[Decimal, int]], gutschein: str | None = None) -> str:
    """Erzeugt einen einfachen Kassenbon."""
    zeilen = [f"{menge} x {preis:>8} EUR" for preis, menge in positionen]
    zeilen.append(f"Summe:   {zwischensumme(positionen):>8} EUR")
    zeilen.append(f"Endpreis:{endpreis(positionen, gutschein):>8} EUR")
    return "\n".join(zeilen)
