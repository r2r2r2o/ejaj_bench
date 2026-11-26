"""test_0184_nested_helper_captures_outer_heapq_import — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('setup,call',[
 ('import heapq as h','h.nlargest'),
 ('from heapq import nlargest as nl','nl'),
])
def test_nested_helper_captures_outer_heapq_import(setup,call):
    code=f'''def top_k(xs,k):
 {setup}
 def helper(): return {call}(k,xs)
 return helper() if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

