"""test_1223_0199_product_spelled_and_no_digits — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0199_product_spelled_and_no_digits():
    task = get_task('instr-h-zakaz-cyfr')
    assert task is not None
    correct = 'Wynik to sześćdziesiąt trzy. Łatwo się pomylić i dodać czynniki zamiast je pomnożyć.'
    format_only = 'Sześćdziesiąt trzy. Uważaj, by nie użyć cyfr w numeracji listy.'
    wrong = correct.replace('sześćdziesiąt trzy', 'sześćdziesiąt dwa')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, correct + ' ١')[0] == 0
    assert _evaluate(task, format_only)[0] < 2 / 3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

