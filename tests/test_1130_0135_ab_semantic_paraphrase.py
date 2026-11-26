"""test_1130_0135_ab_semantic_paraphrase — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0135_ab_semantic_paraphrase():
    task = get_task('dane-interpretacja')
    answer = 'Istotność statystyczna nie została wykazana przy poziomie 0,05, więc brak podstaw do przewagi B i praktycznie należy zebrać więcej obserwacji przed decyzją.'
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

