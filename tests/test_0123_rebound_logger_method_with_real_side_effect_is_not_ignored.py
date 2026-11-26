"""test_0123_rebound_logger_method_with_real_side_effect_is_not_ignored — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_rebound_logger_method_with_real_side_effect_is_not_ignored():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n output=[]\n logger=logging.getLogger("topk")\n logger.info=lambda msg,v: output.extend(v)\n logger.info("result",result)\n return output if k>0 else []'
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

