"""test_1014_adres_node_nie_ma_pustej_wersji — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import re
import importlib.util
import pytest
import pathlib
pytestmark = [pytest.mark.toolchain]

ROOT = pathlib.Path(__file__).resolve().parent.parent


SKRYPT = ROOT / "tools" / "przygotuj_narzedzia.py"


@pytest.fixture(scope="module")
def mod():
    spec = importlib.util.spec_from_file_location("przygotuj_narzedzia", SKRYPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_adres_node_nie_ma_pustej_wersji(mod):
    """Wersja zapasowa musi być konkretna — inaczej powstaje 404.

    Na Windowsie zmienna `NODEVER` była pusta (zepsuty `for /f`), więc adres
    wyglądał tak: `https://nodejs.org/dist/ /node- -win-x64.zip` — podwójna
    spacja i 404, bez informacji, co poszło nie tak.
    """
    zapas = mod._domyslna_wersja_node()
    assert re.fullmatch(r"v\d+\.\d+\.\d+", zapas), f"zła wersja zapasowa: {zapas!r}"
    url = f"https://nodejs.org/dist/{zapas}/node-{zapas}-win-x64.zip"
    assert "  " not in url and "/ /" not in url
    assert "-node-" not in url.replace(f"-{zapas}-win-x64", "-")  # nie ma „node- -"

