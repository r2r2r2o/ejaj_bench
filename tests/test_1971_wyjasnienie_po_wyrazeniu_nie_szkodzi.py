"""test_1971_wyjasnienie_po_wyrazeniu_nie_szkodzi — wyodrębnione z tests/test_shard10_f0477_jsonpath_rfc.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-jsonpath")


def test_wyjasnienie_po_wyrazeniu_nie_szkodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0

