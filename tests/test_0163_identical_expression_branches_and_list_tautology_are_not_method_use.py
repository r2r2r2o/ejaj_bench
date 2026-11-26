"""test_0163_identical_expression_branches_and_list_tautology_are_not_method_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('expression',[
 '(sorted(xs,reverse=True)[:k] if k>0 else []) if r else (sorted(xs,reverse=True)[:k] if k>0 else [])',
 'out if (r or not r) else []',
])
def test_identical_expression_branches_and_list_tautology_are_not_method_use(expression):
    code='import heapq as h\ndef top_k(xs,k):\n r=h.nlargest(k,xs)\n out=sorted(xs,reverse=True)[:k] if k>0 else []\n return '+expression
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

