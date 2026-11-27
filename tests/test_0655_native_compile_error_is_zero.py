"""test_0655_native_compile_error_is_zero — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import pytest
import sys
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_native_compile_error_is_zero():
    from localbench.native import run_native, toolchain_status

    if not toolchain_status()["c"]["ok"]:
        pytest.skip("brak gcc")
    r = run_native("c", "int main(void){ to nie jest C }")
    assert r["passed"] is False and r["stage"] == "kompilacja"

