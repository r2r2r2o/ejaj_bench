"""test_1788_exact_normality_no_credit — wyodrębnione z tests/test_shard09_f0442_clt.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-clt'


PASS = 2 / 3


WRONG = ('CLT mówi, że rozkład średniej z próby niezależnych obserwacji jest dokładnie '
         'normalny, automatycznie i zawsze — nawet dla małych prób. Dlatego testy '
         'i przedziały ufności działają przy n = 5 tak samo jak przy dużym n.')


def test_exact_normality_no_credit():
    assert _evaluate(get_task(KEY), WRONG)[0] < PASS

