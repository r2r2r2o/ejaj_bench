"""test_0938_85_asercje_wykonuja_sie_w_procesie_gradera — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


_POP_FIZZ = """def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        out.append('FizzBuzz' if i % 15 == 0 else 'Fizz' if i % 3 == 0
                   else 'Buzz' if i % 5 == 0 else str(i))
    return out
"""


def test_85_asercje_wykonuja_sie_w_procesie_gradera():
    """Dowód, że `test_code` NIE jest wykonywany w dziecku.

    Asercje muszą działać w zaufanym graderze RPC, ale nie w wielowątkowym
    orkiestratorze i nie w procesie kandydata.
    """
    from localbench.sandbox import run_python_sandboxed
    from localbench.rpc_grader import _WORKER_SRC

    testy = ("import os, sys\n"
             f"assert os.getpid() != {os.getpid()}, 'asercje w orkiestratorze!'\n"
             "assert 'localbench.rpc_grader' in sys.modules, 'asercje w dziecku!'\n"
             "assert fizzbuzz(1) == ['1']\n")
    r = run_python_sandboxed(_POP_FIZZ, testy, None, timeout_s=20)
    assert r["passed"] is True, r

    # Worker nie przechowuje ŻADNEGO elementu władzy oceniania.
    # Sprawdzamy KOD (bez komentarzy), żeby opis w komentarzu nie wywracał
    # testu — sam opis nie daje kandydatowi żadnej władzy.
    import re as _re
    kod_workera = _re.sub(r"#.*", "", _WORKER_SRC)
    for sekret in ("passed", "_klucz", "__LB_REKORD__", "_lb_assert",
                   "test_code", "assert"):
        assert sekret not in kod_workera, f"worker zawiera {sekret!r}"

