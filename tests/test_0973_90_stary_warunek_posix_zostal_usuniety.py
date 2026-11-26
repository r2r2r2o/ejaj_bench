"""test_0973_90_stary_warunek_posix_zostal_usuniety — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _89_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_90_stary_warunek_posix_zostal_usuniety():
    """Regresja #71: `and os.name != "posix"` wylaczalo odmowe na Linuksie."""
    zrodlo = (_89_korzen() / "localbench" / "sandbox.py").read_text(encoding="utf-8")
    assert 'os.name != "posix" and _wymagaj_izolacji' not in zrodlo
    assert "require_host_isolation()" in zrodlo
    assert zrodlo.count("require_host_isolation()") >= 2, \
        "obie galezie run_python_sandboxed musza korzystac z jednej bramy"
    assert "LOCALBENCH_UNSAFE_EXEC" in zrodlo
    from localbench import sandbox
    assert sandbox._wymagaj_izolacji() is True      # stara nazwa zachowana
    assert sandbox.unsafe_exec_enabled() is False

