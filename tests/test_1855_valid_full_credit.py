"""test_1855_valid_full_credit — wyodrębnione z tests/test_shard09_f0457_heron.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-u-pierwiastek'


VALID = ('Herona: x = (x + a/x)/2, średnia z x i ilorazu a/x dla a > 0. Zbieżność '
         'kwadratowa, liczba poprawnych cyfr się podwaja. Warunek stopu: różnica '
         'kolejnych przybliżeń poniżej tolerancji epsilon. Liczba kroków zależy od '
         'startu i tolerancji, nie ma uniwersalnej liczby.')


def test_valid_full_credit():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0

