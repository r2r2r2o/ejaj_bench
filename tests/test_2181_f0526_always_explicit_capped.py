"""test_2181_f0526_always_explicit_capped — wyodrębnione z tests/test_shard10_f0526_measure_context.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("powerbi-u-context-transition")


ABS = (
    "Kontekst wiersza nigdy nie przechodzi sam — zawsze jawnie trzeba użyć "
    "CALCULATE, zawsze potrzebny calculate w każdej mierze modelu."
)


def test_f0526_always_explicit_capped():
    assert _evaluate(TASK, ABS)[0] <= 0.5

