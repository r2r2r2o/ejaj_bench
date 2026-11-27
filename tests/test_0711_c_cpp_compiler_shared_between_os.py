"""test_0711_c_cpp_compiler_shared_between_os — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_c_cpp_compiler_shared_between_os():
    """GCC jest wybierany PIERWSZY — działa tak samo na Windows (MinGW) i Linuksie.

    MSVC (cl.exe) jest tylko fallbackiem: sam plik cl.exe w PATH nie wystarcza,
    bo brakuje INCLUDE/LIB z vcvarsall i kompilacja kończy się
    „cannot open include file 'stdio.h'”.
    """
    from localbench.native import CLANG_NAMES, GCC_NAMES, toolchain_status

    assert GCC_NAMES["c"][0] == "gcc"
    assert GCC_NAMES["cpp"][0] == "g++"
    # clang jest fallbackiem tylko wtedy, gdy nie ma GCC
    assert CLANG_NAMES["c"][0] == "clang"

    status = toolchain_status()
    for lang in ("c", "cpp"):
        assert "flavour" in status[lang]
        if status[lang]["ok"]:
            assert status[lang]["flavour"] in ("gcc", "clang", "msvc")

