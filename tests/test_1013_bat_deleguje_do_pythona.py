"""test_1013_bat_deleguje_do_pythona — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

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


def test_bat_deleguje_do_pythona(mod):
    """`.bat` ma być cienką otoczką — cała logika w testowalnym Pythonie.

    Historia: dwie niezależne implementacje tego samego. Wersja `.bat` pobierała
    MinGW dwa razy, miała zepsuty potok do PowerShell i sklejała adres Node.js
    z pustą wersją (HTTP 404). Wersja Python nie miała żadnego z tych błędów.
    """
    tresc = BAT.read_text(encoding="utf-8")
    assert "przygotuj_narzedzia.py" in tresc, "bat nie woła skryptu Python"
    # nie może mieć WŁASNEJ logiki pobierania
    assert "Invoke-WebRequest" not in tresc, "bat sam pobiera — wróć do delegowania"
    assert "Expand-Archive" not in tresc, "bat sam rozpakowuje — wróć do delegowania"
    assert "winlibs_mingw/releases" not in tresc, "bat ma zaszyty adres MinGW"

