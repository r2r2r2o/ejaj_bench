from localbench.tasks import get_task
from localbench.quality import _evaluate
import pytest

@pytest.mark.parametrize('key,good,bad',[
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5]','Kopiec: [1, 3, 8, 5, 99]'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80','Pre-order: 50, 30, 20, 40, 70, 60, 80, 99'),
 ('ds-bst-przejscie','Pre-order: [50,30,20,40,70,60,80]','Pre-order: 50,30,20,40,70,60,80xyz'),
])
def test_actual_registry_and_dispatch(key,good,bad):
 t=get_task(key)
 assert t.evaluator.__module__ == 'localbench.tasks._shard06_numeric'
 assert _evaluate(t,good)[0]==1
 assert _evaluate(t,bad)[0]==0
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<.5

def test_other_evaluators_not_changed():
 t=get_task('ds-hash-probing')
 assert t.evaluator.__module__ != 'localbench.tasks._shard06_numeric'
 assert _evaluate(t,t.solution)[0]==1

@pytest.mark.parametrize('key,answer',[
 ('ds-kopiec-min','Nie Kopiec: [1, 3, 8, 5] — to błędna odpowiedź.'),
 ('ds-bst-przejscie','Nie Pre-order: 50, 30, 20, 40, 70, 60, 80'),
])
def test_explicitly_negated_labeled_result(key,answer):
 assert _evaluate(get_task(key),answer)[0] == 0

@pytest.mark.parametrize('key,answer',[
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5] — ten wynik jest błędny.'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80 (ten wynik jest błędny).'),
])
def test_reject_postfix_denial(key,answer):
 assert _evaluate(get_task(key),answer)[0] == 0

@pytest.mark.parametrize('key,answer',[
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5] — poprzedni wynik jest błędny.'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80 (poprzedni wynik jest błędny).'),
])
def test_valid_result_after_earlier_wrong_answer(key,answer):
 assert _evaluate(get_task(key),answer)[0] == 1

@pytest.mark.parametrize('key,answer',[
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5] — podana odpowiedź jest niepoprawna.'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80 (powyższa odpowiedź jest niepoprawna).'),
])
def test_reject_other_explicit_result_denial(key,answer):
 assert _evaluate(get_task(key),answer)[0] == 0
