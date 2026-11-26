"""test_1740_references_full_credit — wyodrębnione z tests/test_shard09_f0427_conditioning.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

A = 'prawd-u-warunkowanie-na-niezajsciu'


B = 'prawd-u-warunkowanie-na-sumie'


def test_references_full_credit():
    assert _evaluate(get_task(A), get_task(A).solution or '')[0] == 1.0
    assert _evaluate(get_task(B), get_task(B).solution or '')[0] == 1.0

