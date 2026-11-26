"""test_0285_actual_registry_and_dispatch — wyodrębnione z tests/test_audit_numeric_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,good,bad',[
 ('ds-kopiec-min','Kopiec: [1, 3, 8, 5]','Kopiec: [1, 3, 8, 5, 99]'),
 ('ds-bst-przejscie','Pre-order: 50, 30, 20, 40, 70, 60, 80','Pre-order: 50, 30, 20, 40, 70, 60, 80, 99'),
 ('ds-bst-przejscie','Pre-order: [50,30,20,40,70,60,80]','Pre-order: 50,30,20,40,70,60,80xyz'),
])
def test_actual_registry_and_dispatch(key,good,bad):
 t=get_task(key)
 assert t.evaluator.__module__ == 'localbench.tasks._internal.shard06_numeric'
 assert _evaluate(t,good)[0]==1
 assert _evaluate(t,bad)[0]==0
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<.5

