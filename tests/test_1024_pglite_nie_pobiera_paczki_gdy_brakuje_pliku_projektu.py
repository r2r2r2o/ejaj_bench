"""test_1024_pglite_nie_pobiera_paczki_gdy_brakuje_pliku_projektu — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pytest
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


def test_pglite_nie_pobiera_paczki_gdy_brakuje_pliku_projektu(mod, monkeypatch, tmp_path, capsys):
    from localbench import native, native_ext

    pg = tmp_path / "tools" / "pg"
    pg.mkdir(parents=True)
    for nazwa in ("run_sql.mjs", "package.json", "package-lock.json"):
        (pg / nazwa).touch()
    monkeypatch.setattr(mod, "TOOLS", str(pg.parent))
    monkeypatch.setattr(native_ext, "ROOT", str(tmp_path))
    monkeypatch.setattr(native, "_which", lambda _n: "node")
    monkeypatch.setattr(mod.subprocess, "run", lambda *_a, **_kw: pytest.fail("niepotrzebne npm"))
    assert not mod.zainstaluj_pglite(False)
    assert "plan_polynomial.mjs" in capsys.readouterr().out

