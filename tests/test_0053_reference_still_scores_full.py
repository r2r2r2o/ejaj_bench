"""test_0053_reference_still_scores_full — wyodrębnione z tests/test_audit_dst_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

task=get_task('kod-v-strefy-czasowe-dst')


def test_reference_still_scores_full():
    assert _evaluate(task,task.solution)[0]==1

