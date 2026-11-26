"""test_2044_bez_monitora_nie_przechodzi — wyodrębnione z tests/test_shard10_f0492_async_only.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-v-201-202")


def test_bez_monitora_nie_przechodzi():
    odp = "Operacja trwa, więc odpowiedź 202 Accepted; klient czeka na wynik."
    assert _evaluate(TASK, odp)[0] < 2 / 3

