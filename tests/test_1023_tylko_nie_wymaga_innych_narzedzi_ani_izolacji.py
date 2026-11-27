"""test_1023_tylko_nie_wymaga_innych_narzedzi_ani_izolacji — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pytest
import sys
import importlib.util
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


def test_tylko_nie_wymaga_innych_narzedzi_ani_izolacji(mod, monkeypatch):
    monkeypatch.setattr(sys, "argv", [str(SKRYPT), "--tylko", "node"])
    monkeypatch.setattr(mod, "stan", lambda: {"node": "node", "gcc": None})
    monkeypatch.setattr(mod, "zainstaluj_node", lambda *_a, **_k: True)
    monkeypatch.setattr(mod, "zainstaluj_mingw", lambda *_: pytest.fail("nie wybrano MinGW"))
    monkeypatch.setattr(mod, "raport_izolacji", lambda: False)
    assert mod.main() == 0

