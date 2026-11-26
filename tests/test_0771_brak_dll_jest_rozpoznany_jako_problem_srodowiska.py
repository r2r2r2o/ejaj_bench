"""test_0771_brak_dll_jest_rozpoznany_jako_problem_srodowiska — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_brak_dll_jest_rozpoznany_jako_problem_srodowiska():
    """Brak bibliotek MinGW musi dać czytelny komunikat, a nie gołe zero."""
    from localbench.native import _brakuje_dll

    assert _brakuje_dll("The code execution cannot proceed because libstdc++-6.dll was not found.") \
        == "libstdc++-6.dll"
    assert _brakuje_dll("... because libgcc_s_seh-1.dll was not found.") == "libgcc_s_seh-1.dll"
    assert _brakuje_dll("Program exited with code 0xc0000135")          # kod błędu Windows
    assert _brakuje_dll("zwykłe wyjście programu, wszystko ok") == ""

