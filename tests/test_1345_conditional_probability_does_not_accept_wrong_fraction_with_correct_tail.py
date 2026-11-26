"""test_1345_conditional_probability_does_not_accept_wrong_fraction_with_correct_tail — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_conditional_probability_does_not_accept_wrong_fraction_with_correct_tail():
    bad='Warunkowanie: P(1)=0,2/0,5=0,6; P(2)=0,4. E=1,4.'
    assert score('prob-u-oczekiwanie-warunkowe',bad) < PASS_THRESHOLD

