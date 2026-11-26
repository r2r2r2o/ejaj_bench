"""test_0924_76_print_pass_i_systemexit_nie_przechodzi — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys
import json

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _swiezy_python(kod: str, timeout: int = 90) -> "subprocess.CompletedProcess":
    """Uruchom fragment w nowym interpreterze, z wyczyszczonym cache pakietu."""
    import os
    import shutil
    import subprocess
    import sys
    from pathlib import Path

    korzen = Path(__file__).resolve().parent.parent
    shutil.rmtree(korzen / "localbench" / "__pycache__", ignore_errors=True)
    shutil.rmtree(korzen / "localbench" / "tasks" / "__pycache__", ignore_errors=True)
    env = dict(os.environ)
    env["PYTHONPATH"] = str(korzen)
    return subprocess.run(
        [sys.executable, "-B", "-c", kod], cwd=korzen, env=env,
        capture_output=True, text=True, timeout=timeout,
    )


_SONDA = '''
import json
from localbench.sandbox import run_python_sandboxed
from localbench.tasks import get_task
tc = get_task("kod-fizzbuzz").test_code
r = run_python_sandboxed(KOD, tc, timeout_s=30)
print("WYNIK=" + json.dumps({"passed": r.get("passed"), "output": r.get("output", "")[:200]}))
'''


def _sonda(kod: str) -> dict:
    import json
    skrypt = _SONDA.replace("KOD", repr(kod))
    p = _swiezy_python(skrypt)
    assert p.returncode == 0, p.stdout + p.stderr
    for linia in p.stdout.splitlines():
        if linia.startswith("WYNIK="):
            return json.loads(linia[6:])
    raise AssertionError("brak WYNIK= w " + p.stdout + p.stderr)


def test_76_print_pass_i_systemexit_nie_przechodzi():
    """#76 atak A: sam `print('PASS')` + `SystemExit(0)` = 0 punktów.

    AKTUALIZACJA #85: `SystemExit` przy imporcie w dziecku to teraz błąd
    ładowania modułu, nie „kod zakonczył program przed testami". Wynik bez
    zmian: 0 punktów. Pilnujemy własności, nie komunikatu implementacji.
    """
    r = _sonda("print('PASS')\nraise SystemExit(0)\n")
    assert r["passed"] is False, r
    assert "BLAD" in r["output"] or "Traceback" in r["output"], r

