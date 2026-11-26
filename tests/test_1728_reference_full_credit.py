"""test_1728_reference_full_credit — wyodrębnione z tests/test_shard09_f0423_scanf_guard.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-v-scanf-i-niezainicjalizowana-zmienna'


def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0
    assert 'oba konieczne' not in (t.solution or '')

