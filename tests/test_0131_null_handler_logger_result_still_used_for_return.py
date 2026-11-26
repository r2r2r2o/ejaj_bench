"""test_0131_null_handler_logger_result_still_used_for_return — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_null_handler_logger_result_still_used_for_return():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n logger=logging.getLogger("topk")\n logger.addHandler(logging.NullHandler())\n logger.info("%s",result)\n return result if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

