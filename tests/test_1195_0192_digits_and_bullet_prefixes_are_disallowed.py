"""test_1195_0192_digits_and_bullet_prefixes_are_disallowed — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0192_digits_and_bullet_prefixes_are_disallowed():
    task = get_task('instr-v-trzy-powody-bez-cyfr')
    numbered = '1. Testy chronią przed regresją.\n2. Dają odwagę do refaktoryzacji.\n3. Stanowią dokumentację zachowania.'
    assert _evaluate(task, numbered)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.solution + ' ١')[0] == 0
    assert _evaluate(task, '- ' + task.solution)[0] == 0
    assert _evaluate(task, '• ' + task.solution)[0] == 0
    assert _evaluate(task, task.prompt)[0] < .5

