"""test_1699_references_full_credit — wyodrębnione z tests/test_shard09_f0415_gil_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

V = 'py-v-gil-i-watki'


U = 'py-u-gil-a-watki'


def test_references_full_credit():
    assert _evaluate(get_task(V), get_task(V).solution or '')[0] == 1.0
    assert _evaluate(get_task(U), get_task(U).solution or '')[0] == 1.0

