"""test_0185_nested_helper_mutates_captured_heapq_alias — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_nested_helper_mutates_captured_heapq_alias():
    code='''def top_k(xs,k):
 import heapq as h
 def sabotage(): h.heapify=lambda v:None
 sabotage()
 h.heapify([])
 return sorted(xs,reverse=True)[:k] if k>0 else []'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

