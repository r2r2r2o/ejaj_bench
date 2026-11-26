"""test_1948_sam_argument_nie_wystarcza — wyodrębnione z tests/test_shard10_f0473_fn_union_pair.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-v-rozpoznanie-unii-funkcja")


def test_sam_argument_nie_wystarcza():
    odp = ("Parametry są kontrawariantne, więc string | number nie pasuje. Wystarczy "
           "zawęzić typ w miejscu wywołania: typeof x === 'string' i strażnik typu "
           "rozwiązuje problem. Alternatywa to przecięcie (overload sygnatur). "
           "Rzutowanie przez as jest unsound i psuje bezpieczeństwo.")
    assert _evaluate(TASK, odp)[0] < 2 / 3

