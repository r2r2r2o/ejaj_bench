"""test_0083_slices_which_may_contain_elements_remain_visible — wyodrębnione z tests/test_audit_heapq_copy_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k
import pytest

@pytest.mark.parametrize('expr',['r[3:1:-1]','r[1:3:2]','r[-1:0:-1]',
                                  'r[-3:-1]','r[-1:-3:-1]','r[1:-1]'])
def test_slices_which_may_contain_elements_remain_visible(expr):
    code=f'import heapq\ndef top_k(xs,k):\n r=heapq.nlargest(k,xs)\n return {expr}\n'
    assert heapq_call_in_top_k(code)

