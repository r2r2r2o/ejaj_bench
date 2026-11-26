"""test_2177_bez_kierunku_nie_przechodzi — wyodrębnione z tests/test_shard10_f0525_active_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("powerbi-v-relacja-nieaktywna")


def test_bez_kierunku_nie_przechodzi():
    odp = "Relacja jest aktywna i filtr przepływa do wizualizacji."
    assert _evaluate(TASK, odp)[0] < 2 / 3

