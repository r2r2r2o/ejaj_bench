"""test_1834_wrong_pu_draws_no_credit — wyodrębnione z tests/test_shard09_f0452_basics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-podstawy'


PASS = 2 / 3


def test_wrong_pu_draws_no_credit():
    wrong = 'fd idzie do przodu. rt skręca w prawo. pu rysuje linię. pd opuszcza pióro i rysuje.'
    assert _evaluate(get_task(KEY), wrong)[0] < PASS

