"""test_0860_run_odrzuca_filtr_bez_zadan — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_run_odrzuca_filtr_bez_zadan(tmp_path):
    """`--task literówka` przechodziło bez słowa, rc=0, plan „wyglądał dobrze".

    Wada zmierzona: `localbench run --dry-run --task nieistniejace-zadanie`
    wypisywało PLAN i kończyło się `rc=0`. Dopiero `run_quality` rzucał
    `ValueError: Brak zadań spełniających filtr` — ale PO starcie przebiegu,
    a przy `--layers speed` nie rzucał go wcale (filtr zadań nie dotyczy tej
    warstwy), więc użytkownik dostawał plan nieodpowiadający intencji.

    Warunek: filtr, który nie wybiera niczego, kończy się `rc=2` i mówi
    KTÓRY klucz jest błędny oraz jaka była najbliższa znana nazwa.
    """
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _run(*args):
        return subprocess.run([sys.executable, "-m", "localbench", "run", "--dry-run", *args],
                              capture_output=True, text=True, cwd=root)

    # 1) nieistniejący klucz — błąd, nie cichy plan
    r = _run("--task", "nieistniejace-zadanie")
    assert r.returncode == 2, f"rc={r.returncode}, oczekiwano 2"
    assert "filtr nie wybiera" in r.stdout.lower(), r.stdout[:300]
    assert "nieistniejace-zadanie" in r.stdout

    # 2) literówka — musi podpowiedzieć prawdziwy klucz
    r = _run("--task", "mat-rozwiazanie")
    assert r.returncode == 2, r.returncode
    assert "czy chodziło o" in r.stdout, r.stdout[:400]
    assert "mat-rownanie" in r.stdout

    # 3) poprawny klucz — działa i MÓWI, ile zadań wybrał
    r = _run("--task", "mat-rownanie")
    assert r.returncode == 0, r.stderr[-300:]
    assert "Wybrane zadania jakości: 1 z" in r.stdout, r.stdout[:300]

    # 4) warstwa speed nie dotyczy zadań jakości — nie może wywalić przebiegu
    r = _run("--layers", "speed")
    assert r.returncode == 0, r.stdout[:200]
    assert "PLAN (dry-run)" in r.stdout

