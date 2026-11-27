"""test_1021_ustawia_kotlinc_w_katalogu_wykrywanym_przez_benchmark — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pytest
import sys
import zipfile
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


def test_ustawia_kotlinc_w_katalogu_wykrywanym_przez_benchmark(mod, monkeypatch, tmp_path):
    from localbench import native, native_ext

    monkeypatch.setattr(mod, "TOOLS", str(tmp_path / "tools"))
    monkeypatch.setattr(native, "TOOLS_DIR", mod.TOOLS)
    monkeypatch.setattr(native_ext, "ROOT", str(tmp_path))
    monkeypatch.setattr(native.shutil, "which", lambda *_a, **_k: None)

    def pobierz_fixture(_url, cel):
        with zipfile.ZipFile(cel, "w") as archiwum:
            archiwum.writestr("kotlinc/bin/kotlinc", "#!/bin/sh\n")
            archiwum.writestr("kotlinc/bin/kotlinc.bat", "@echo off\n")
        return True

    monkeypatch.setattr(mod, "_pobierz", pobierz_fixture)
    assert callable(getattr(mod, "zainstaluj_kotlin", None)), "brak instalatora Kotlina"
    assert mod.zainstaluj_kotlin()
    launcher = "kotlinc.bat" if sys.platform == "win32" else "kotlinc"
    assert native_ext.kotlinc_path() == str(tmp_path / "tools" / "kotlinc" / "bin" / launcher)
    monkeypatch.setattr(mod, "_pobierz", lambda *_: pytest.fail("ponowne pobranie Kotlina"))
    assert mod.zainstaluj_kotlin()

