"""test_1132_0134_sd_requires_deadline_risk_explanation — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0134_sd_requires_deadline_risk_explanation():
    task = get_task('dane-statystyka')
    assert 'Termin wynosi 5 dni' in task.prompt
    assert _evaluate(task, 'Odchylenie: 2.83\nZespół B: 2 z 5 przekraczają termin, a A żaden.')[0] == 1
    assert _evaluate(task, 'Odchylenie: 2.83\nOdchylenie populacyjne wynosi 2.83.')[0] < 2/3
    assert _evaluate(task, 'Odchylenie: 2.83\nZespół A, bo wszystkie czasy są identyczne.')[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1

