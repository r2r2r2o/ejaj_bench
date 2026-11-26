"""test_0119_rebound_logging_module_is_not_ignored — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_rebound_logging_module_is_not_ignored():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logging=type("Local",(),{})()\n logging.info=lambda msg,v: None\n logging.info("result",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert heapq_call_in_top_k(code)

