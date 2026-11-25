"""Deterministyczne mutacje, 98 wspólnych oraz 2 osobne cele; nie oryginalny utracony plik sweep-leads.

Wynik nie poświadcza matematycznej poprawności każdego celu ani wszystkich parafraz.
"""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
CASES=json.loads((Path(__file__).parent/'f0017_numeric_targets.json').read_text())
@pytest.mark.parametrize('case',CASES,ids=lambda c:c['key'])
def test_rejected_numeric_target_does_not_count(case):
    t=get_task(case['key']); n=case['target']; w=case['wrong']
    for answer in (f'Wynik: nie {n}, lecz {w}.', f'Wynik {n} jest błędny. Poprawny wynik: {w}.'):
        assert _evaluate(t,answer)[0]<2/3, (case,answer)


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

def test_mean_conflicting_second_labeled_answer_rejected():
    t=get_task('rozum-srednia')
    assert _evaluate(t,'Wynik: 3.83. Wynik: 143.')[0]==0
    assert _evaluate(t,t.solution)[0]==1
