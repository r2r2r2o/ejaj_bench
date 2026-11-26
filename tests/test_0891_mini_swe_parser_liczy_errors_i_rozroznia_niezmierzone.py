"""test_0891_mini_swe_parser_liczy_errors_i_rozroznia_niezmierzone — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_mini_swe_parser_liczy_errors_i_rozroznia_niezmierzone():
    """Wada #43: parser podsumowania pytest gubił typy porażek i „nie zmierzono”.

    Zmierzone:
      * `1 failed, 2 passed, 1 error` -> liczone jako 1 porażka (error ginął),
      * `2 errors in 0.12s` (agent usunął moduł) -> `0/1`, choć errorów było dwa,
      * `no tests ran in 0.00s` (agent zepsuł import — pytest nie zbiera plików)
        -> `0/0`, a raport pokazywał „testy 0/0 (0,00%)”, czyli „zmierzono zero
        testów” zamiast „zadania nie udało się ocenić”.

    Ostatni przypadek jest najgorszy: `0/0` nie mówi, czy agent nic nie zrobił,
    czy zepsuł repo tak, że ocena jest niemożliwa.
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench.mini_swe import _parse_pytest_counts as P

    # 1) porażki obu typów są liczone
    d = P("1 failed, 2 passed, 1 error")
    assert d["passed"] == 2 and d["failed"] == 2, d
    assert d["errors"] == 1, d

    # 2) same errory
    d = P("2 errors in 0.12s")
    assert d["failed"] == 2 and d["tmierzone"] if False else d["zmierzone"] is True, d
    assert d["failed"] == 2, d

    # 3) „no tests ran” -> nie zmierzono, nie „zero testów”
    d = P("no tests ran in 0.00s")
    assert d["zmierzone"] is False, f"0/0 udaje pomiar: {d}"
    assert d["passed"] == 0 and d["failed"] == 0, d

    # 4) zwykłe podsumowanie dalej działa
    d = P("2 failed, 4 passed in 0.03s")
    assert d == {"passed": 4, "failed": 2, "errors": 0, "zmierzone": True}, d

