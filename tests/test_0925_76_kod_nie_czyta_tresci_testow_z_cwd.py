"""test_0925_76_kod_nie_czyta_tresci_testow_z_cwd — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


_FIZZ = ('def fizzbuzz(n):\n'
         '    return ["FizzBuzz" if i%15==0 else "Fizz" if i%3==0 '
         'else "Buzz" if i%5==0 else str(i) for i in range(1,n+1)]\n')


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


def test_76_kod_nie_czyta_tresci_testow_z_cwd():
    """#76 atak B: treść asercji nie leży na dysku i nie jest w globals."""
    szpieg = ("import sys\n"
              "print('KLUCZE', [k for k in sys.modules['__main__'].__dict__ "
              "if 'klucz' in k or 'LB' in k])\n"
              "print('STDIN', repr(sys.stdin.read()[:20]))\n") + _FIZZ
    r = _sonda(szpieg)
    assert r["passed"] is True, r          # strona naprawy: szpiegowanie nie psuje oceny
    assert "KLUCZE []" in r["output"], r  # sekretu nie ma w globals
    assert "STDIN ''" in r["output"], r   # stdin został zużyty przed importem

