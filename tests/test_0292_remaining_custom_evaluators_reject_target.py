"""test_0292_remaining_custom_evaluators_reject_target — wyodrębnione z tests/test_audit_numeric_rejection_sweep.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,target,reason', [
 ('rozum-srednia','3.83',''),
 ('dane-statystyka','2.83',' Zespół B przekroczył termin w 2 przypadkach.'),
])
def test_remaining_custom_evaluators_reject_target(key,target,reason):
    label='Wynik' if key=='rozum-srednia' else 'Odchylenie'
    for answer in (f'{label}: nie {target}, lecz 143.'+reason,
                   f'{label}: {target} jest błędny. Poprawny wynik: 143.'+reason):
        assert _evaluate(get_task(key),answer)[0]<2/3
    t=get_task(key)
    assert _evaluate(t,t.solution)[0]==1

