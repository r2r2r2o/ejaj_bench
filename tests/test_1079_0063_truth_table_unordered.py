"""test_1079_0063_truth_table_unordered — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0063_truth_table_unordered():
    task = get_task('log-kod-tabela-prawdy')
    answer = task.solution.replace('for a in (False, True):', 'for a in (True, False):').replace('for b in (False, True):', 'for b in (True, False):')
    assert _evaluate(task, '```python\n' + answer + '\n```')[0] == 1
    wrong = answer.replace('stack.append(x and y)', 'stack.append(x or y)')
    assert _evaluate(task, '```python\n' + wrong + '\n```')[0] == 0

