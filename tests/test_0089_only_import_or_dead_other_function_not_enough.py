"""test_0089_only_import_or_dead_other_function_not_enough — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('code',[
    'import heapq\ndef top_k(xs,k): return sorted(xs,reverse=True)[:k]',
    'import heapq\ndef helper(xs,k): return heapq.nlargest(k,xs)\ndef top_k(xs,k): return sorted(xs,reverse=True)[:k]',
    'def top_k(xs,k): return sorted(xs,reverse=True)[:k]',
])
def test_only_import_or_dead_other_function_not_enough(code):
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

