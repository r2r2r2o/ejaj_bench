"""test_1022_przygotowanie_kontynuuje_po_awarii_pobierania — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import sys
import zipfile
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


def test_przygotowanie_kontynuuje_po_awarii_pobierania(mod, monkeypatch, capsys):
    def uszkodzone_archiwum(_tryb):
        raise zipfile.BadZipFile("uszkodzone archiwum")

    wykonane = []
    for nazwa, funkcja in {
        "zainstaluj_mingw": uszkodzone_archiwum,
        "zainstaluj_node": lambda *_a, **_k: wykonane.append("node") or True,
        "zainstaluj_pglite": lambda *_: wykonane.append("pglite") or True,
        "zainstaluj_jave": lambda: wykonane.append("java") or True,
        "zainstaluj_kotlin": lambda: wykonane.append("kotlin") or True,
        "zainstaluj_python": lambda: wykonane.append("python") or True,
    }.items():
        monkeypatch.setattr(mod, nazwa, funkcja, raising=False)
    monkeypatch.setattr(mod, "stan", lambda: {})
    monkeypatch.setattr(mod, "raport_izolacji", lambda: True)
    monkeypatch.setattr(sys, "argv", [str(SKRYPT)])
    assert mod.main() == 1
    assert set(wykonane) == {"node", "pglite", "java", "kotlin", "python"}
    assert wykonane.index("java") < wykonane.index("kotlin")
    assert wykonane.index("node") < wykonane.index("pglite")
    assert "uszkodzone archiwum" in capsys.readouterr().out

