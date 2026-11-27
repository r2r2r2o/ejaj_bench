"""test_1025_jdk_z_archiwum_jest_widoczny_dla_gradera — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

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


def test_jdk_z_archiwum_jest_widoczny_dla_gradera(mod, monkeypatch, tmp_path):
    from localbench import native

    monkeypatch.setattr(mod, "TOOLS", str(tmp_path / "tools"))
    monkeypatch.setattr(native, "TOOLS_DIR", mod.TOOLS)
    monkeypatch.setattr(native.shutil, "which", lambda *_a, **_kw: None)
    monkeypatch.setattr(mod, "_platforma", lambda: ("win", "x64"))

    def pobierz_fixture(url, cel):
        assert "/windows/x64/jdk/" in url
        with zipfile.ZipFile(cel, "w") as archiwum:
            for n in ("java", "javac"):
                archiwum.writestr(f"jdk-21-test/bin/{n}.exe", b"fixture")
        return True

    monkeypatch.setattr(mod, "_pobierz", pobierz_fixture)
    assert mod.zainstaluj_jave()
    assert (tmp_path / "tools" / "jdk" / "bin" / "javac.exe").is_file()
    if sys.platform == "win32":
        assert native.toolchain_status()["java"]["ok"]

