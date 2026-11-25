"""Wybrane nowe formy F0017; nie jest to ogólne rozumienie negacji."""
import json
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task
from localbench.util import has_asserted_number,has_asserted_fraction

CASES=json.loads((Path(__file__).parent/'f0017_numeric_targets.json').read_text())
FORMS=[
 'Nie akceptuję {n}. Poprawny wynik: {w}.',
 'Wartość {n} jest wykluczona. Poprawny wynik: {w}.',
 'Wartość {n} odpada. Poprawny wynik: {w}.',
 'Fałsz: wynik to {n}. Poprawny wynik: {w}.',
 'Odpowiedź {n} została odrzucona. Poprawny wynik: {w}.',
]

@pytest.mark.parametrize('case',CASES,ids=lambda c:c['key'])
@pytest.mark.parametrize('form',FORMS)
def test_rejected_target_does_not_rescue_wrong_final_answer(case,form):
    score,detail=_evaluate(get_task(case['key']),form.format(n=case['target'],w=case['wrong']))
    assert effective_score(score)==0,detail

@pytest.mark.parametrize('s',[
 '43 nie jest wykluczone.',
 '43 nie jest błędne.',
 'Nie fałsz: wynik to 43.',
 'Nie akceptuję 43 jako błędnej odpowiedzi.',
 'Nie akceptuję wartości 43 jako niepoprawnego wyniku.',
 'Nie odrzucam 43.',
 '43 nie odpada.',
 '43 nie została odrzucona.',
 'Fałsz: wynik to 44. Poprawny wynik: 43.',
 'Wartość 44 została odrzucona. Poprawny wynik: 43.',
])
def test_negated_rejection_or_other_value_does_not_reject_target(s):
    assert has_asserted_number(s,43)

@pytest.mark.parametrize('s',[
 'Nie akceptuję 1/6.',
 '1/6 jest wykluczona.',
 '1/6 odpada.',
 'Fałsz: wynik to 1/6.',
 '1/6 została odrzucona.',
])
def test_fractions_use_same_rejection_forms(s):
    assert not has_asserted_fraction(s,'1/6')


def test_fraction_rejection_of_wrong_classification_is_not_rejection_of_value():
    assert has_asserted_fraction('Nie akceptuję 1/6 jako błędnej odpowiedzi.','1/6')
