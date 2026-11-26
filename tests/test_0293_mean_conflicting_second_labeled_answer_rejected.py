"""test_0293_mean_conflicting_second_labeled_answer_rejected — wyodrębnione z tests/test_audit_numeric_rejection_sweep.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_mean_conflicting_second_labeled_answer_rejected():
    t=get_task('rozum-srednia')
    assert _evaluate(t,'Wynik: 3.83. Wynik: 143.')[0]==0
    assert _evaluate(t,t.solution)[0]==1

