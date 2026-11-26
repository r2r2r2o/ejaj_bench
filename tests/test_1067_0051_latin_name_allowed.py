"""test_1067_0051_latin_name_allowed — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0051_latin_name_allowed():
    task = get_task('logika-blad-wnioskowania')
    assert _evaluate(task, 'Niepoprawne: affirmatio consequentis.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

