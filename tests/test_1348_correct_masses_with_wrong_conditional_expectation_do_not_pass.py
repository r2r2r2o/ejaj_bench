"""test_1348_correct_masses_with_wrong_conditional_expectation_do_not_pass — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_correct_masses_with_wrong_conditional_expectation_do_not_pass():
    answer='Warunkowanie: P(1)=0,6 oraz P(2)=0,4. E=1,6.'
    assert score('prob-u-oczekiwanie-warunkowe',answer) < PASS_THRESHOLD

