"""test_1328_structured_clone_does_not_clone_functions — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_structured_clone_does_not_clone_functions():
    task=get_task('js-json-clone')
    bad='JSON gubi undefined, funkcje i Date. structuredClone kopiuje również funkcje.'
    good='JSON gubi undefined, funkcje i Date. structuredClone nie kopiuje funkcji.'
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    score,detail=_evaluate(task,good)
    assert score==1,detail

