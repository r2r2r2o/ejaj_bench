"""test_1899_wzorzec_nie_zawiera_blednej_tezy — wyodrębnione z tests/test_shard10_f0464_cbc_nonlinear.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("crypto-v-iv-wielokrotny")


def test_wzorzec_nie_zawiera_blednej_tezy():
    sol = (TASK.solution or "").lower()
    assert "iv się skraca" not in sol and "iv sie skraca" not in sol

