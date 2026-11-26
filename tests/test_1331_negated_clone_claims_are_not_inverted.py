"""test_1331_negated_clone_claims_are_not_inverted — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_negated_clone_claims_are_not_inverted():
    task=get_task('js-json-clone')
    for ending in ('structuredClone nie jest gorsze.', 'structuredClone nie zawsze kopiuje funkcje.'):
        score,detail=_evaluate(task,'JSON gubi undefined, funkcje i Date. '+ending)
        assert score==1,detail
    score,detail=_evaluate(task,'JSON gubi undefined, funkcje i Date. structuredClone jest gorsze.')
    assert score < PASS_THRESHOLD, detail

