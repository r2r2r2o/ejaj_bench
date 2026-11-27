"""test_1016_mingw_pobierany_raz_na_wyjscie — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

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


def test_mingw_pobierany_raz_na_wyjscie(mod):
    """Pobieranie MinGW jest wołane z JEDNEGO miejsca.

    W `.bat` stało:
        call :sprawdz_kompilator gcc / if errorlevel 1 call :pobierz_mingw
        call :sprawdz_kompilator g++ / if errorlevel 1 call :pobierz_mingw
    a `:sprawdz_kompilator` po sukcesie nie zerował ERRORLEVEL — więc po gcc
    leciało pobieranie 260 MB, a potem drugie dla g++.
    """
    zrodlo = SKRYPT.read_text(encoding="utf-8")
    w_main = zrodlo[zrodlo.index("def main()"):]
    assert w_main.count("zainstaluj_mingw(") == 1, \
        "zainstaluj_mingw wołane więcej niż raz — grozi podwójnym pobieraniem"

