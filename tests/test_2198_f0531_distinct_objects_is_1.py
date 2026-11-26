"""test_2198_f0531_distinct_objects_is_1 — wyodrębnione z tests/test_shard10_f0531_slicing_dynamic.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-h-obciecie-obiektu")


NEG = (
    "Slicing: powstaje osobna kopia Figura (obcięcie, kopie części bazowej), "
    "której typ dynamiczny to Figura — dispatch idzie przez vtable kopii "
    "(polimorfizm po dynamicznym). Referencja/wskaźnik zachowuje Kwadrat. "
    "Destruktor: niszczona kopia (zniszcz bazy) i osobno oryginał."
)


def test_f0531_distinct_objects_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

