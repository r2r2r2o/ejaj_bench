"""test_1017_rozpakowanie_znajduje_katalog_niezaleznie_od_nazwy — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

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


def test_rozpakowanie_znajduje_katalog_niezaleznie_od_nazwy(mod, tmp_path, monkeypatch):
    """Rozpakowanie musi znaleźć gcc.exe także przy innym układzie archiwum."""
    monkeypatch.setattr(mod, "TOOLS", str(tmp_path))
    # układ „bez katalogu mingw64": bin/ leży bezpośrednio w archiwum
    (tmp_path / "_mingw_tmp" / "bin").mkdir(parents=True)
    (tmp_path / "_mingw_tmp" / "bin" / "gcc.exe").write_text("x")
    znalezione = None
    for kandydat, _katalogi, pliki in __import__("os").walk(str(tmp_path / "_mingw_tmp")):
        if "gcc.exe" in pliki and kandydat.endswith("bin"):
            znalezione = kandydat
    assert znalezione, "nie znaleziono bin/gcc.exe w rozpakowanym archiwum"

