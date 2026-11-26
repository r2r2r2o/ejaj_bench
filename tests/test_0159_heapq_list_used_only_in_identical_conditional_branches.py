"""test_0159_heapq_list_used_only_in_identical_conditional_branches — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('imp,call',[('import heapq as h','h.nlargest'),('from heapq import nlargest as nl','nl')])
def test_heapq_list_used_only_in_identical_conditional_branches(imp,call):
    code=imp+'\ndef top_k(xs,k):\n r='+call+'(k,xs)\n out=sorted(xs,reverse=True)[:k] if k>0 else []\n return out if r else out'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

