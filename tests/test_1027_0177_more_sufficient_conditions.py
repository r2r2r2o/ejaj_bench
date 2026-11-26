"""test_1027_0177_more_sufficient_conditions — wyodrębnione z tests/test_partial_stage.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0177_more_sufficient_conditions():
    t = get_task('wniosk-u-dowody-rozkladowe')
    prefix = 'Nie wynika. A={0}, B={0,1}, C={0,2}. '
    for condition in ('A=B', 'B=A', 'B=C', 'C=B', 'B ⊆ A', 'B ⊆ C', 'B ∪ C = C'):
        assert _evaluate(t, prefix + 'Dodatkowy warunek ' + condition + ' wystarczy.')[0] == 1, condition
    for condition in ('A=C', 'A ⊆ B', 'A ⊆ C', 'B ⊇ A'):
        assert _evaluate(t, prefix + 'Dodatkowy warunek ' + condition + ' wystarczy.')[0] == 0, condition
    for clause in ('Warunek B ⊆ A nie wystarczy.', 'Warunek B ⊆ A jest niewystarczający.', 'Warunek B ⊆ A nie gwarantuje wniosku.'):
        assert _evaluate(t, prefix + clause)[0] == 0, clause
    assert _evaluate(t, t.solution)[0] == 1

