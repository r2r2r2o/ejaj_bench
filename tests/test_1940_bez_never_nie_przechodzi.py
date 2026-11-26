"""test_1940_bez_never_nie_przechodzi — wyodrębnione z tests/test_shard10_f0471_if_chain.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-h-wyczerpujaca-unia")


def test_bez_never_nie_przechodzi():
    odp = "Switch po kind z gałęzią default rzucającą błąd wykonania dla nieznanego wariantu."
    assert _evaluate(TASK, odp)[0] < 2 / 3

