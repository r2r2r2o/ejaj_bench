"""test_2180_f0526_measure_context_is_1 — wyodrębnione z tests/test_shard10_f0526_measure_context.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("powerbi-u-context-transition")


NEG = (
    "Miara liczy w kontekście filtra bez kontekstu wiersza; pusta grupa daje "
    "sumę całej tabeli. Goła agregacja w kontekście wiersza wymaga CALCULATE, "
    "a użycie miary modelu w wierszu automatycznie przechodzi (transition)."
)


def test_f0526_measure_context_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

