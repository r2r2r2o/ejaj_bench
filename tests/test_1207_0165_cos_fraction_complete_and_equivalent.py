"""test_1207_0165_cos_fraction_complete_and_equivalent — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0165_cos_fraction_complete_and_equivalent():
    task = get_task('vec-kat-cos')
    assert _evaluate(task, 'cos = 14/9 ≈ 1.5556')[0] == 0
    assert _evaluate(task, 'cos = 8/18 ≈ 0.4444')[0] == 1
    assert _evaluate(task, 'cos = 4/9 ≈ 1.0')[0] < 2/3
    assert _evaluate(task, 'cos = 4/0 ≈ 0.4444')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

