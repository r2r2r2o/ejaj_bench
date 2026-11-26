"""test_0127_rebound_setlevel_with_real_side_effect_not_ignored — wyodrębnione z tests/test_audit_heapq_method.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench._python_method_review import heapq_call_in_top_k

def test_rebound_setlevel_with_real_side_effect_not_ignored():
    code='import heapq\nimport logging\ndef top_k(xs,k):\n result=heapq.nlargest(k,xs)\n output=[]\n logger=logging.getLogger("topk")\n logger.setLevel=lambda level: output.extend(result)\n logger.setLevel(logging.INFO)\n return output if k>0 else []'
    assert heapq_call_in_top_k(code)
    assert _evaluate(get_task('ds-topk-kod'),code)[0]==1

