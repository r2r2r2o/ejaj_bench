"""test_0157_heapq_dictionary_update_cannot_fake_use — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('mutation',[
 "h.__dict__.update(heapify=lambda x: None)",
 "vars(h).update({'heapify': lambda x: None})",
 "h.__dict__.pop('heapify'); h.__dict__['heapify']=lambda x: None",
])
def test_heapq_dictionary_update_cannot_fake_use(mutation):
    code='import heapq as h\ndef top_k(xs,k):\n '+mutation+'\n h.heapify([])\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

