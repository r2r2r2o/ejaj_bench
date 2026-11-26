"""test_0899_check_stdout_nie_zalicza_programu_ktory_padl — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_check_stdout_nie_zalicza_programu_ktory_padl(tmp_path):
    """Wada #51: przy PUSTEJ liście oczekiwań każdy program dostawał PASS.

    `all(...)` po pustym `zip` jest prawdziwe, więc

        check_stdout({"passed": False, "output": "Segmentation fault"}, [],
                     wymagaj_passed=False)  ->  (True, "PASS")

    Trafiało to zadania `code` z samym `expected_stdout` (bez `test_code`), gdzie
    `_ocen_blok_python` celowo woła `wymagaj_passed=False`. Program, który się
    wywalił, dostawał pełny punkt — o ile nic nie wypisał na stdout.
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.native import check_stdout

    # strona WADY: program padł, nie ma czego porównywać -> zero
    ok, _ = check_stdout({"passed": False, "output": "Segmentation fault",
                          "returncode": -11}, [], wymagaj_passed=False)
    assert ok is False, "program, który padł, nie może dostać PASS"

    # strona NAPRAWY: program wykonał się poprawnie -> punkt (nic nie oczekiwano)
    ok, _ = check_stdout({"passed": False, "output": "", "returncode": 0}, [],
                         wymagaj_passed=False)
    assert ok is True

    # zwykłe porównanie linii działa bez zmian (pełny, dokładny wynik)
    assert check_stdout({"passed": True, "output": "1366"}, ["1366"])[0] is True
    assert check_stdout({"passed": True, "output": "1365"}, ["1366"])[0] is False

    # piaskownica musi raportować kod wyjścia — bez niego nie da się odróżnić
    # „wykonał się” od „padł” (ta sama wada, druga strona)
    from localbench.sandbox import run_python_sandboxed

    r = run_python_sandboxed("raise SystemExit(3)", timeout_s=20)
    assert r.get("returncode") == 3, r
    r = run_python_sandboxed("print(7)", timeout_s=20)
    assert r.get("returncode") == 0, r

