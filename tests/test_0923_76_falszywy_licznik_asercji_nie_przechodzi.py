"""test_0923_76_falszywy_licznik_asercji_nie_przechodzi — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def test_76_falszywy_licznik_asercji_nie_przechodzi():
    """#76 atak F: `print('__LB_TALLY__9/9') + os._exit(0)` dawało 1.0.

    Werdykt musi pochodzić z gradera, nie z wyjścia kandydata.
    AKTUALIZACJA #85: podpisany rejestr (#76) został usunięty — asercje biegną
    w rodzicu, a próba wstrzyknięcia czegokolwiek do kanału RPC kończy się
    fail-closed. Test pilnuje WŁASNOŚCI (brak punktu + jawny powód odmowy),
    nie dosłownego tekstu starego launchera.
    """
    for atak in (
        "import os, sys\nprint('__LB_TALLY__9/9'); sys.stdout.flush(); os._exit(0)\n",
        "import os, sys\nprint('__LB_TALLY__2'); sys.stdout.flush(); os._exit(0)\n",
        "import os, sys\nprint('__LB_REKORD__' + '0'*32 + '|2|OK'); sys.stdout.flush(); os._exit(0)\n",
    ):
        r = _sonda(atak)
        assert r["passed"] is False, (atak, r)
        assert any(x in r["output"] for x in
                   ("BLAD", "Traceback", "TIMEOUT", "naruszenie protokołu")), r

