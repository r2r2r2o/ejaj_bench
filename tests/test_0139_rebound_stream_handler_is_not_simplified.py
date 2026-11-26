"""test_0139_rebound_stream_handler_is_not_simplified — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_rebound_stream_handler_is_not_simplified():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logging.StreamHandler=lambda: logging.NullHandler()\n logger=logging.getLogger("x")\n logger.addHandler(logging.StreamHandler())\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

