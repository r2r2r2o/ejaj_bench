"""test_1890_brak_etykiety_nie_przechodzi — wyodrębnione z tests/test_shard10_f0462_any_inverse.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-mod-odwrotnosc")


def test_brak_etykiety_nie_przechodzi():
    assert _evaluate(TASK, "27")[0] == 0.0

