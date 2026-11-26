"""test_1958_odwrocony_kierunek_nie_przechodzi — wyodrębnione z tests/test_shard10_f0475_brand_direction.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-v-typ-znacznikowy")


def test_odwrocony_kierunek_nie_przechodzi():
    odp = ("Branded types (opaque): UserId = string & { brand }. Przecięcie sprawia, że UserId "
           "nie jest przypisywalny do OrderId ani do gołego napisu. Brand jest erased w kompilacji, "
           "więc trzeba rzutowania as UserId i walidacji w runtime.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

