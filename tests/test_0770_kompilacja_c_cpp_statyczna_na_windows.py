"""test_0770_kompilacja_c_cpp_statyczna_na_windows — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kompilacja_c_cpp_statyczna_na_windows(monkeypatch):
    """`-static` musi być w komendzie, żeby exe nie zależał od DLL-ek MinGW.

    Zgłoszenie użytkownika: przy każdym uruchomieniu skompilowanego programu Windows
    pokazywał „The code execution cannot proceed because libstdc++-6.dll was not found”
    i „…libgcc_s_seh-1.dll was not found”. Pliki są w `tools/mingw64/bin`, ale nie ma
    ich w PATH, a bez `-static` exe ich potrzebuje.
    """
    import os as _os

    from localbench.native import _compile_cmd

    # na Windows flaga jest obowiązkowa dla GCC/clang
    monkeypatch.setattr(_os, "name", "nt")
    gcc = _compile_cmd("c", {"path": "gcc", "flavour": "gcc"}, "out", "a.c")
    gpp = _compile_cmd("cpp", {"path": "g++", "flavour": "gcc"}, "out", "a.cpp")
    assert "-static" in gcc and "-static" in gpp
    assert gcc.index("-static") > 0            # flaga obok pozostałych, nie zamiast -O2
    assert "-O2" in gcc

    # MSVC nie zna `-static`
    msvc = _compile_cmd("cpp", {"path": "cl.exe", "flavour": "msvc"}, "out.exe", "a.cpp")
    assert "-static" not in msvc

