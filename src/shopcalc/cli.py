"""Kommandozeile, z. B.: shopcalc 19.99x2 5.00 --gutschein WILLKOMMEN10"""

import argparse
from decimal import Decimal

from shopcalc.pricing import endpreis


def parse_position(text: str) -> tuple[Decimal, int]:
    """Liest eine Position wie '19.99x2' (Einzelpreis x Menge, Menge optional)."""
    preis, _, menge = text.partition("x")
    return Decimal(preis), int(menge or 1)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="shopcalc", description="Berechnet den Endpreis eines Warenkorbs."
    )
    parser.add_argument("positionen", nargs="+", help="Einzelpreis und Menge, z. B. 19.99x2")
    parser.add_argument("--gutschein", help="Gutscheincode, z. B. WILLKOMMEN10")
    args = parser.parse_args(argv)
    positionen = [parse_position(p) for p in args.positionen]
    print(f"Endpreis: {endpreis(positionen, args.gutschein)} EUR")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
