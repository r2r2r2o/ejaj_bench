"""test_0111_helper_with_argument_call_is_not_ignored — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_helper_with_argument_call_is_not_ignored():
    code='import heapq\ndef report(v): print(v)\ndef identity(v): return v\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n report(identity(result))\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

