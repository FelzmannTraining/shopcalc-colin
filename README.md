# shopcalc

Preisrechner mit Gutscheinen – das Demo-Projekt für das Seminar **GitHub für EntwicklerInnen**.

## Einrichten

```bash
python -m venv .venv
source .venv/Scripts/activate   # Git Bash unter Windows
# source .venv/bin/activate     # Linux und macOS
pip install -e ".[dev]"
pytest -q
```

## Verwenden

```bash
shopcalc 19.99x2 5.00 --gutschein WILLKOMMEN10
```

## Aufbau

| Pfad | Inhalt |
|---|---|
| `src/shopcalc/pricing.py` | Preisberechnung und Gutscheine |
| `src/shopcalc/cli.py` | Kommandozeile |
| `tests/` | Tests mit pytest |

## Branches für die Übungen

| Branch | Wofür |
|---|---|
| `uebung/*` | Ausgangslage einer Übung |
| `loesung/*` | Musterlösung zum Vergleich mit `git diff` |
| `stand/*` | Sauberer Zwischenstand, falls etwas schiefgegangen ist |
| `release/1.0` | Ausgelieferte Version 1.0, nimmt Hotfixes auf |

## Versandkosten

Ab 50 EUR Warenwert ist der Versand kostenlos, darunter kostet er 4,90 EUR.
