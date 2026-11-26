"""test_1922_wzorzec_wyjasnia_funkcyjne_t — wyodrębnione z tests/test_shard10_f0468_fn_state.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

TASK = get_task("ts-hooks")


def test_wzorzec_wyjasnia_funkcyjne_t():
    sol = (TASK.solution or "").lower()
    assert "inicjalizator" in sol and "updater" in sol

