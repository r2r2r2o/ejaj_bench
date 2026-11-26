"""test_0876_filtr_czesciowo_bledny_tez_jest_bledem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_filtr_czesciowo_bledny_tez_jest_bledem():
    """Jeden zły klucz wśród dobrych NIE MOŻE zniknąć bez słowa.

    Wada #25 (zmierzona): walidacja filtra odzywała się tylko wtedy, gdy filtr nie
    wybrał NICZEGO. Przy mieszance dobrych i złych kluczy:

        --task mat-rownanie --task NIE-MA-TAKIEGO --task kod-fizzbuzz
        -> "Wybrane zadania jakości: 2 z 1786", rc=0

    Użytkownik był przekonany, że puścił 3 zadania. Tak samo `--task polski-ortografia`
    (klucz nieistniejący) obok czterech poprawnych: przebieg miał 4 zadania zamiast 5,
    bez śladu w logu. Wcześniejsza naprawa (§13) dotyczyła tylko filtra, który nie
    wybiera niczego — połowicznie.
    """
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _run(*args):
        return subprocess.run([sys.executable, "-m", "localbench", "run", "--dry-run", *args],
                              capture_output=True, text=True, cwd=root)

    # 1) dwa dobre + jeden zły -> rc=2, wskazany zły klucz, plan NIE powstaje
    r = _run("--task", "mat-rownanie", "--task", "NIE-MA-TAKIEGO", "--task", "kod-fizzbuzz")
    assert r.returncode == 2, f"rc={r.returncode}\n{r.stdout[:400]}"
    assert "NIE-MA-TAKIEGO" in r.stdout, r.stdout[:300]
    assert "PLAN (dry-run)" not in r.stdout, "plan powstał mimo złego klucza"
    assert "2 z 3" in r.stdout, r.stdout[:300]

    # 2) literówka podpowiada prawdziwy klucz (jak przy filtrze pustym)
    r = _run("--task", "mat-rownanie", "--task", "mat-rozwiazanie")
    assert r.returncode == 2, r.returncode
    assert "czy chodziło o" in r.stdout and "mat-rownanie" in r.stdout, r.stdout[:400]

    # 3) same poprawne klucze dalej działają
    r = _run("--task", "mat-rownanie", "--task", "kod-fizzbuzz")
    assert r.returncode == 0, r.stderr[-300:]
    assert "Wybrane zadania jakości: 2 z" in r.stdout, r.stdout[:300]
    assert "PLAN (dry-run)" in r.stdout

