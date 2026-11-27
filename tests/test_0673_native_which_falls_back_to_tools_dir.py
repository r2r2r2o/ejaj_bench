"""test_0673_native_which_falls_back_to_tools_dir — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_native_which_falls_back_to_tools_dir(tmp_path, monkeypatch):
    """`_which` poza PATH ma jeszcze szukać w `tools/` (pobrane kompilatory)."""
    from localbench import native, native_ext

    fake_tools = tmp_path / "tools"
    (fake_tools / "mingw64" / "bin").mkdir(parents=True)
    (fake_tools / "mingw64" / "bin" / "gcc.exe").write_text("x")
    monkeypatch.setattr(native, "TOOLS_DIR", str(fake_tools))
    monkeypatch.setattr(native.shutil, "which", lambda _n: None)

    assert native._which("gcc") == str(fake_tools / "mingw64" / "bin" / "gcc.exe")
    assert native_ext._which("gcc") == native._which("gcc")

