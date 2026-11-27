"""test_0654_native_catches_wrong_output — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import pytest
import sys
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_native_catches_wrong_output():
    """Ta sama kompilacja, zła liczba -> ocena musi spaść."""
    from localbench.native import check_stdout, run_native, toolchain_status

    if not toolchain_status()["c"]["ok"]:
        pytest.skip("brak gcc")
    code = '#include <stdio.h>\nint main(void){printf("OK 43\\n");return 0;}'
    ok, _ = check_stdout(run_native("c", code), ["OK 42"])
    assert ok is False

