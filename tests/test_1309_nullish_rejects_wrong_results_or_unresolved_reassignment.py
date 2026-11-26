"""test_1309_nullish_rejects_wrong_results_or_unresolved_reassignment — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('example',[
 "0 ?? 'A' daje 0, 0 || 'A' daje 'a'.",
 'Niech x = 0; x ?? 5 daje 5, x || 5 daje 5.',
 'Niech x = 0; x = 1; x ?? 5 daje 1, x || 5 daje 1.',
 '0n ?? 0n daje 0n, 0n || 0n daje 0n.',
])
def test_nullish_rejects_wrong_results_or_unresolved_reassignment(example):
    answer='?? dla null i undefined, || dla falsy. '+example
    score,detail=_evaluate(get_task('js-nullish'),answer)
    assert score < PASS_THRESHOLD, detail

