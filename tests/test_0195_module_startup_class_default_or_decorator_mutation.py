"""test_0195_module_startup_class_default_or_decorator_mutation — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('startup',[
'''class C:
 heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]''',
'''def setup(x=setattr(heapq,'nlargest',lambda k,x:sorted(x,reverse=True)[:k])): pass''',
'''def deco(f):
 heapq.nlargest=lambda k,x: sorted(x,reverse=True)[:k]
 return f
@deco
def unrelated(): pass''',
])
def test_module_startup_class_default_or_decorator_mutation(startup):
    code=f'''import heapq
{startup}
def top_k(xs,k): return heapq.nlargest(k,xs) if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

