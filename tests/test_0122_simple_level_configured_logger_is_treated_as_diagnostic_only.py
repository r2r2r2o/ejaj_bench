"""test_0122_simple_level_configured_logger_is_treated_as_diagnostic_only — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench._python_method_review import heapq_call_in_top_k

def test_simple_level_configured_logger_is_treated_as_diagnostic_only():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.setLevel(logging.INFO)\n logger.info("%s",result)\n return sorted(xs,reverse=True)[:k] if k>0 else []'
    assert not heapq_call_in_top_k(code)

