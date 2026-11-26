"""test_0116_multiple_same_named_helpers_are_not_assumed_to_be_logging — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_multiple_same_named_helpers_are_not_assumed_to_be_logging():
    code='import heapq\ndef log(v): print(v)\ndef log(v): return v\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n return log(result) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

