"""test_1203_0156_fpt_xp_comparison_matches_clarified_prompt — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0156_fpt_xp_comparison_matches_clarified_prompt():
    task = get_task('alg-u-sparametryzowany')
    answer = ('Parametryzowana złożoność: FPT ma czas f(k)·n^c ze stałym c niezależnym od k; '
              'XP ma czas n^{f(k)}. Przykładowe parametry to treewidth oraz rozmiar vertex cover. '
              'Dla FPT n nie występuje w wykładniku zależnym od k. Nie należy utożsamiać '
              'wielomianu dla ustalonego k z FPT.')
    assert 'FPT' in task.prompt and 'XP' in task.prompt
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, 'Nie wiem.')[0] < 2/3

