"""test_0170_consumed_frame_dictionary_can_retrieve_heapq_result — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('builtin',['locals','vars'])
def test_consumed_frame_dictionary_can_retrieve_heapq_result(builtin):
    code=f'''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 out={builtin}()['r']
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

