"""test_1939_switch_nadal_przechodzi — wyodrębnione z tests/test_shard10_f0471_if_chain.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-h-wyczerpujaca-unia")


def test_switch_nadal_przechodzi():
    odp = ("Switch po kind z gałęzią default przypisującą do never; nowy wariant "
           "daje błąd kompilacji (exhaustive check).")
    assert _evaluate(TASK, odp)[0] == 1.0

