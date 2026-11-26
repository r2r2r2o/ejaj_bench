"""test_1346_only_async_architecture_does_not_cross_pass_threshold — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_only_async_architecture_does_not_cross_pass_threshold():
    answer='Asynchronicznie przez SQS z pollingiem, nie zwiększaj timeout. Synchroniczne API nie powinno trwać 12 s.'
    assert score('aws-lambda-limit',answer) < PASS_THRESHOLD

