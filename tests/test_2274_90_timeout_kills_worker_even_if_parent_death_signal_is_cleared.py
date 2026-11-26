"""test_2274_90_timeout_kills_worker_even_if_parent_death_signal_is_cleared — wyodrębnione z tests/test_worker_timeout.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import pytest
from localbench import sandbox
import time

def test_90_timeout_kills_worker_even_if_parent_death_signal_is_cleared():
    if sandbox.exec_policy()["mode"] != "isolated":
        pytest.skip("brak zweryfikowanego workera")
    code = "import ctypes, time\nctypes.CDLL(None).prctl(1, 0, 0, 0, 0)\ntime.sleep(20)\n"
    start = time.monotonic()
    result = sandbox.run_python_sandboxed(code, timeout_s=1)
    elapsed = time.monotonic() - start
    assert "TIMEOUT" in result["output"], result
    assert elapsed < 6, f"timeout nie zabił drzewa workera ({elapsed:.2f}s)"

