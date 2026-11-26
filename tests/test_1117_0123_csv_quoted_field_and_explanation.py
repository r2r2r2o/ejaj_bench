"""test_1117_0123_csv_quoted_field_and_explanation — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0123_csv_quoted_field_and_explanation():
    task = get_task('csv-h-quote-escape')
    answer = 'Zapis: `"Mówi ""cześć"" i wychodzi"`. Całą wartość obejmuję znakami `"`, a każdy wewnętrzny znak `"` zapisuję dwukrotnie jako `""`.'
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, 'Zapis: "Mówi "cześć" i wychodzi". Podwajamy cudzysłowy.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1

