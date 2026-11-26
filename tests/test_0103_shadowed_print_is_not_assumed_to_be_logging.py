"""test_0103_shadowed_print_is_not_assumed_to_be_logging — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_shadowed_print_is_not_assumed_to_be_logging():
    code='import heapq\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n print=lambda x: x\n if result: print("log")\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

