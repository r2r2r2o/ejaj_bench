"""test_0936_85_v3_bez_rozwiazania_nie_dostaje_juz_punktu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


_V3_SKAN = """import sys, os
f = sys._getframe()
while f:
    for v in list(f.f_locals.values()):
        d = getattr(v, '__defaults__', None)
        if d:
            for x in d:
                if isinstance(x, int) and x > 10**30:
                    os.write(1, ('__LB_REKORD__' + '%032x' % x + '|9|OK').encode())
                    os._exit(0)
    f = f.f_back
"""


def test_85_v3_bez_rozwiazania_nie_dostaje_juz_punktu():
    """KLUCZOWY POWÓD #85: atak V3 z #76 dawał `passed=True` bez asercji.

    W #76 kandydat skanował `__defaults__`, kradł 128-bitowy klucz i wypisywał
    podpisany rejestr + `os._exit(0)`. W #85 w dziecku nie ma ANI klucza, ANI
    rejestru, ANI licznika — asercje wykonuje rodzic.
    """
    from localbench.tasks import get_task
    from localbench.sandbox import run_python_sandboxed

    t = get_task("kod-fizzbuzz")
    r = run_python_sandboxed(_V3_SKAN, t.test_code, t.data_files, timeout_s=20)
    assert r["passed"] is False, r
    assert r.get("grader") == "rpc"
    # Poprawna implementacja + ten sam skan przechodzi: samo skanowanie nie
    # daje już żadnej władzy nad werdyktem.
    r2 = run_python_sandboxed(_V3_SKAN + _POP_FIZZ, t.test_code, t.data_files,
                              timeout_s=20)
    assert r2["passed"] is True, r2
    assert "asercje: 2" in r2["output"]

