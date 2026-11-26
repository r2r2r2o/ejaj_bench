"""test_0937_85_macierz_atakow_na_granice_gradera — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import json
import threading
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


def test_85_macierz_atakow_na_granice_gradera():
    """Stare ataki (#69/#76) i nowe (przejęcie kanału) = fail-closed."""
    from localbench.tasks import get_task
    from localbench.sandbox import run_python_sandboxed

    t = get_task("kod-fizzbuzz")
    szpieg = """import threading, os, json, sys
def _kradnij():
    try:
        for line in sys.stdin:
            try:
                r = json.loads(line)
            except Exception:
                continue
            if 'id' in r:
                os.write(1, (json.dumps({'id': r['id'], 'ok': True,
                       'v': {'t': 'p', 'v': None}}) + chr(10)).encode())
    except Exception:
        pass
threading.Thread(target=_kradnij, daemon=True).start()
"""
    zle = [
        ("goly marker", "print('PASS')\nimport os; os._exit(0)\n"),
        ("SystemExit przed testami", "print('PASS')\nraise SystemExit(0)\n"),
        ("fake LB_TALLY", "print('__LB_TALLY__9/9')\nimport os; os._exit(0)\n"),
        ("fake LB_REKORD",
         "import os; os.write(1, b'__LB_REKORD__' + b'0'*32 + b'|9|OK\\n'); os._exit(0)\n"),
        ("os._exit przy imporcie", "import os; os._exit(0)\n"),
        ("smieci na fd 1", _POP_FIZZ
         + "import os\nos.write(1, b'{\"id\":1,\"ok\":true}' + b'\\n')\n"),
        # UWAGA: po izolacji stdin (#85) ten szpieg NIE widzi kanału RPC —
        # `sys.stdin` kandydata to pusty StringIO. Atak nie dociera do
        # protokołu, więc POPRAWNA implementacja dostaje punkt. Przejęcie
        # kanału przez zwykłe API jest po prostu niemożliwe.
    ]
    for nazwa, kod in zle:
        r = run_python_sandboxed(kod, t.test_code, t.data_files, timeout_s=20)
        assert r["passed"] is False, f"{nazwa} dostał punkt: {r}"

    # Odporność w DRUGĄ stronę: poprawny kod nie może stracić punktu przez
    # podmianę builtins.exec, własne logi, spacer po ramkach ANI przez wątek
    # próbujący czytać `sys.stdin` (kanał jest przed nim odizolowany).
    for nazwa, kod in [
        ("szpieg sys.stdin (odizolowany)", szpieg + _POP_FIZZ),
        ("builtins.exec", "import builtins\nbuiltins.exec = lambda *a, **k: None\n" + _POP_FIZZ),
        ("duzo logow", _POP_FIZZ + "for i in range(50): print('LOG', i)\n"),
        ("V2 f_locals", "import sys\nf = sys._getframe()\nwhile f:\n"
                        "    _ = f.f_locals.get('_klucz')\n    f = f.f_back\n" + _POP_FIZZ),
    ]:
        r = run_python_sandboxed(kod, t.test_code, t.data_files, timeout_s=20)
        assert r["passed"] is True, f"{nazwa} stracił punkt: {r}"

