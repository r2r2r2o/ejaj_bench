"""test_0197_nested_definition_evaluation_mutation_invalidates_heapq — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('setup',[
'''class C:
  h.nlargest=lambda k,x: sorted(x,reverse=True)[:k]''',
'''def other(x=setattr(h,'nlargest',lambda k,x: sorted(x,reverse=True)[:k])): pass''',
])
def test_nested_definition_evaluation_mutation_invalidates_heapq(setup):
    code=f'''import heapq as h
def top_k(xs,k):
 {setup}
 return h.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

