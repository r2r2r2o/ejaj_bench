"""test_0143_never_called_helper_monkeypatch_does_not_hide_real_heapq — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_never_called_helper_monkeypatch_does_not_hide_real_heapq():
    code='import heapq as h\ndef unused(): h.heapify=lambda v: None\ndef top_k(xs,k): return h.nlargest(k,xs) if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

