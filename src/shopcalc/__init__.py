"""shopcalc – Preisrechner mit Gutscheinen."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("shopcalc")
except PackageNotFoundError:  # Paket ist nicht installiert
    __version__ = "0.0.0"
