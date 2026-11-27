"""test_1018_bat_nie_polega_na_errorlevel_po_funkcji — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import importlib.util
import pytest
import pathlib
pytestmark = [pytest.mark.toolchain]

ROOT = pathlib.Path(__file__).resolve().parent.parent


SKRYPT = ROOT / "tools" / "przygotuj_narzedzia.py"


BAT = ROOT / "tools" / "Uruchom-Windows.bat"


@pytest.fixture(scope="module")
def mod():
    spec = importlib.util.spec_from_file_location("przygotuj_narzedzia", SKRYPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_bat_nie_polega_na_errorlevel_po_funkcji(mod):
    """.bat nie może mieć własnych funkcji ustawiających ERRORLEVEL.

    Cała ta klasa błędów znika, gdy `.bat` nie ma logiki — ten test pilnuje,
    żeby nikt jej tam z powrotem nie dopisał.
    """
    tresc = BAT.read_text(encoding="utf-8")
    assert ":sprawdz_kompilator" not in tresc
    assert ":pobierz_mingw" not in tresc
    assert ":pobierz_node" not in tresc

