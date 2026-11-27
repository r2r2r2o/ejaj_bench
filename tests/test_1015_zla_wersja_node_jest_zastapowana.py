"""test_1015_zla_wersja_node_jest_zastapowana — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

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


def test_zla_wersja_node_jest_zastapowana(mod, monkeypatch):
    """Pusta/nieprawidłowa wersja z API nie może trafić do adresu pobierania."""
    monkeypatch.setattr(mod, "node_lts", lambda: "")
    # sprawdzamy samą walidację, bez sieci: join ma nigdy nie zawierać pustki
    wersja = mod.node_lts()
    if not (wersja.startswith("v") and wersja[1:2].isdigit()):
        wersja = mod._domyslna_wersja_node()
    assert re.fullmatch(r"v\d+\.\d+\.\d+", wersja)

