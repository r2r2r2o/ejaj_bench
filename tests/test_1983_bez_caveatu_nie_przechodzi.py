"""test_1983_bez_caveatu_nie_przechodzi — wyodrębnione z tests/test_shard10_f0480_no_parser_brands.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-h-duplikaty-kluczy")


def test_bez_caveatu_nie_przechodzi():
    odp = "Typowy parser zatrzymuje jedną wartość — zwykle wygrywa ostatni duplikat."
    assert _evaluate(TASK, odp)[0] < 2 / 3

