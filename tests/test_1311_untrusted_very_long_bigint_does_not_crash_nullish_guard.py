"""test_1311_untrusted_very_long_bigint_does_not_crash_nullish_guard — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_untrusted_very_long_bigint_does_not_crash_nullish_guard():
    text='?? dla null i undefined, || dla falsy. 0n ?? '+('9'*5000)+'n, 0n || '+('9'*5000)+'n.'
    score,detail=_evaluate(get_task('js-nullish'),text)
    assert score < PASS_THRESHOLD, detail

