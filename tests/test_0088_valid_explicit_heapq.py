"""test_0088_valid_explicit_heapq — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('code',[
    'import heapq as h\ndef top_k(xs,k): return h.nlargest(k,xs) if k>0 else []',
    'from heapq import nlargest as nl\ndef top_k(xs,k): return nl(k,xs) if k>0 else []',
    'import heapq\ndef helper(xs,k): return heapq.nlargest(k,xs) if k>0 else []\ndef top_k(xs,k): return helper(xs,k)',
])
def test_valid_explicit_heapq(code):
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

