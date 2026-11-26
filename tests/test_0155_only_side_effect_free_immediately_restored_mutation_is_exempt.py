"""test_0155_only_side_effect_free_immediately_restored_mutation_is_exempt — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('mutation',[
 'saved=h.heapify\n h.heapify=lambda v: None\n h.heapify=lambda v: None',
 'saved=h.heapify\n h.heapify=lambda v: None\n h.heapify([])\n h.heapify=saved',
 'saved=h.heapify\n h.heapify=lambda v, x=h.heapify([]): None\n h.heapify=saved',
])
def test_only_side_effect_free_immediately_restored_mutation_is_exempt(mutation):
    code='import heapq as h\ndef top_k(xs,k):\n '+mutation+'\n h.heapify([])\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)

