"""test_2133_polowa_semantyki_czesciowo — wyodrębnione z tests/test_shard10_f0514_value_copy_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cs-h-struktura-vs-klasa")


def test_polowa_semantyki_czesciowo():
    odp = "Struktura jest typem wartościowym: powstaje kopia całej struktury."
    assert _evaluate(TASK, odp)[0] == 0.5

