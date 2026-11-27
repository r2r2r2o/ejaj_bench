"""test_0653_native_toolchain_runs_real_code — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import pytest
import sys
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_native_toolchain_runs_real_code():
    """Kompilacja i uruchomienie C musi działać naprawdę, nie „na papierze”."""
    from localbench.native import check_stdout, run_native, toolchain_status

    st = toolchain_status()
    if not st["c"]["ok"]:
        pytest.skip("brak gcc w systemie")

    code = '#include <stdio.h>\nint main(void){printf("OK 42\\n");return 0;}'
    r = run_native("c", code)
    ok, detail = check_stdout(r, ["OK 42"])
    assert ok, detail

