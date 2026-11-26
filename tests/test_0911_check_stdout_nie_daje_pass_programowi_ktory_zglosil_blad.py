"""test_0911_check_stdout_nie_daje_pass_programowi_ktory_zglosil_blad — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_check_stdout_nie_daje_pass_programowi_ktory_zglosil_blad():
    """Wady #63 i #64: PASS dla programu, który wypisał wynik i się wywalił.

    `check_stdout` porównywało `len(got) >= len(want)` i tylko pierwsze linie —
    więc program wypisujący poprawny wynik, a potem `Segmentation fault`,
    dostawał PASS. W ścieżce natywnej `wymagaj_passed=False`, więc `passed`
    (i kod wyjścia) było **ignorowane**: `returncode = -11` nie trafiał nawet
    do wyniku `run_native` (#64), a sam stdout wyglądał dobrze.

    Zmierzone na prawdziwym C: program `printf("Suma: 5050"); *(int*)0 = 1;`
    dostawał PASS za zadanie `c-petla-suma`.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.native import check_stdout

    # strona WADY: nadmiar będący śladem błędu unieważnia wynik
    assert check_stdout({"passed": True, "returncode": 0,
                         "output": "3\nTraceback (most recent call last):"}, ["3"])[0] is False
    assert check_stdout({"passed": True, "returncode": 0,
                         "output": "3\nSegmentation fault (core dumped)"}, ["3"])[0] is False
    assert check_stdout({"passed": True, "returncode": 0,
                         "output": "3\nMemoryError"}, ["3"])[0] is False

    # strona WADY (#64): sygnał zakończenia łamie PASS w ścieżce natywnej
    assert check_stdout({"passed": False, "returncode": -11, "output": "3"},
                        ["3"], wymagaj_passed=False)[0] is False
    assert check_stdout({"passed": False, "returncode": 1, "output": "3"},
                        ["3"], wymagaj_passed=False)[0] is False

    # strona NAPRAWY: poprawny program i zwykła diagnostyka nadal przechodzą
    assert check_stdout({"passed": True, "returncode": 0, "output": "3"}, ["3"])[0] is True
    assert check_stdout({"passed": True, "returncode": 0, "output": "3\ndebug: x=5"}, ["3"])[0] is True
    assert check_stdout({"passed": False, "returncode": 0, "output": "3"},
                        ["3"], wymagaj_passed=False)[0] is True
    # „error: 0” w POPRAWNEJ odpowiedzi nie może unieważniać wyniku
    assert check_stdout({"passed": True, "returncode": 0, "output": "bledy: 0\nerror: 0"},
                        ["bledy: 0", "error: 0"])[0] is True

