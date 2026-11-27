"""test_0664_kotlin_toolchain_lub_pominiecie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_kotlin_toolchain_lub_pominiecie():
    """Kotlin: albo realnie kompiluje (PASS), albo ToolchainMissing - nigdy ciche 0."""
    from localbench.native_ext import ToolchainMissing, kotlinc_path, run_kotlin

    code = 'fun main() { println((1..3).sum()) }'
    if not kotlinc_path():
        try:
            run_kotlin(code)
        except ToolchainMissing:
            return
        raise AssertionError("brak kotlinc, a run_kotlin nie rzucił ToolchainMissing")
    result = run_kotlin(code, timeout_s=180)
    assert result["passed"], result["output"]
    assert "6" in result["output"]

