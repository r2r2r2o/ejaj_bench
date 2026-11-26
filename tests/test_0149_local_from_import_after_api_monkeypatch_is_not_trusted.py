"""test_0149_local_from_import_after_api_monkeypatch_is_not_trusted — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('helper',[False,True])
def test_local_from_import_after_api_monkeypatch_is_not_trusted(helper):
    setup='def sabotage(): h.nlargest=lambda k,x: sorted(x,reverse=True)[:k]\n' if helper else ''
    mutation='sabotage()' if helper else 'h.nlargest=lambda k,x: sorted(x,reverse=True)[:k]'
    code='import heapq as h\n'+setup+'def top_k(xs,k):\n '+mutation+'\n from heapq import nlargest as nl\n return nl(k,xs) if k>0 else []'
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

