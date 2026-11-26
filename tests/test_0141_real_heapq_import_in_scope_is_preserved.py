"""test_0141_real_heapq_import_in_scope_is_preserved — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('code',[
 '''import heapq as h
def unrelated(h): return h
def top_k(xs,k): return h.nlargest(k,xs) if k>0 else []''',
 '''def top_k(xs,k):
 import heapq as h
 return h.nlargest(k,xs) if k>0 else []''',
 '''from heapq import nlargest as nl
def unrelated(nl): return nl
def top_k(xs,k): return nl(k,xs) if k>0 else []''',
 '''def top_k(xs,k):
 from heapq import nlargest as nl
 return nl(k,xs) if k>0 else []''',
])
def test_real_heapq_import_in_scope_is_preserved(code):
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

