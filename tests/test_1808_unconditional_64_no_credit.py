"""test_1808_unconditional_64_no_credit — wyodrębnione z tests/test_shard09_f0447_fwer.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-u-wielokrotne-testowanie'


PASS = 2 / 3


WRONG = ('Przy braku efektu każde z 20 testów ma 5% szans na wynik istotny, więc oczekiwana '
         'liczba fałszywych trafień to 20 × 0,05 = 1. Szansa na co najmniej jedno fałszywe '
         'trafienie to 1 − 0,95²⁰ ≈ 0,64, czyli 64%. Potrzebna korekta Bonferroniego dla '
         'całej rodziny wielokrotnego testowania.')


def test_unconditional_64_no_credit():
    assert _evaluate(get_task(KEY), WRONG)[0] < PASS

