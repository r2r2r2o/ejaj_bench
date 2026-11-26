"""test_0176_discarded_known_snapshot_lookup_does_not_hide_unused_heapq — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('builtin',['locals','vars'])
def test_discarded_known_snapshot_lookup_does_not_hide_unused_heapq(builtin):
    code=f'''import heapq as h
def top_k(xs,k):
 r=h.nlargest(k,xs)
 snap={builtin}()
 snap["r"]
 out=sorted(xs,reverse=True)[:k] if k>0 else []
 return out if r else out'''
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==0

