"""test_0133_rebound_null_handler_is_not_assumed_safe — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_rebound_null_handler_is_not_assumed_safe():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("x")\n logging.NullHandler=lambda: logging.StreamHandler()\n logger.addHandler(logging.NullHandler())\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

