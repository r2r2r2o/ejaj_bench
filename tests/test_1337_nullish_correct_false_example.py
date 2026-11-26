"""test_1337_nullish_correct_false_example — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_nullish_correct_false_example():
    answer='?? tylko dla null i undefined, || dla falsy. false ?? 3 daje false, false || 3 daje 3.'
    assert score('js-nullish',answer)==1

