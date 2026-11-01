from decimal import Decimal

from shopcalc.cli import main, parse_position


def test_parse_position_mit_menge():
    assert parse_position("19.99x2") == (Decimal("19.99"), 2)


def test_parse_position_ohne_menge():
    assert parse_position("5.00") == (Decimal("5.00"), 1)


def test_main_gibt_endpreis_aus(capsys):
    assert main(["19.99x2", "5.00"]) == 0
    assert "Endpreis: 44.98 EUR" in capsys.readouterr().out
