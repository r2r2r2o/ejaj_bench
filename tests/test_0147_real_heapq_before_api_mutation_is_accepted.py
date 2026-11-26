"""test_0147_real_heapq_before_api_mutation_is_accepted — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_real_heapq_before_api_mutation_is_accepted():
    code = '''import heapq
def top_k(xs,k):
 result=heapq.nlargest(k,xs) if k>0 else []
 saved=heapq.heapify
 heapq.heapify=lambda v: None
 heapq.heapify=saved
 return result'''
    assert _evaluate(get_task('ds-topk-kod'), code)[0] == 1

