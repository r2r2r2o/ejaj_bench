"""test_1370_top_ip_reference_passes_multiple_independent_inputs — wyodrębnione z tests/test_shard07_runtime_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_top_ip_reference_passes_multiple_independent_inputs():
    t=get_task('linux-potok')
    score,detail=_evaluate(t,t.solution)
    assert score==1,detail

