"""test_0712_compile_cmd_flags_per_compiler — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_compile_cmd_flags_per_compiler():
    """GCC i MSVC mają różne flagi — jedna funkcja musi obsłużyć oba."""
    from localbench.native import _compile_cmd

    gcc = _compile_cmd("c", {"path": "gcc", "flavour": "gcc"}, "out", "a.c")
    assert "-std=c11" in gcc and "-lm" in gcc and "-o" in gcc

    gccpp = _compile_cmd("cpp", {"path": "g++", "flavour": "gcc"}, "out", "a.cpp")
    assert "-std=c++17" in gccpp and "-lm" not in gccpp

    msvc = _compile_cmd("cpp", {"path": "cl.exe", "flavour": "msvc"}, "out.exe", "a.cpp")
    assert "/nologo" in msvc and "/std:c++17" in msvc and "/EHsc" in msvc
    assert any(f.startswith("/Fe") for f in msvc)
    assert "-std=c++17" not in msvc, "MSVC nie zna flag GCC"

