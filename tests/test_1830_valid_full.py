"""test_1830_valid_full — wyodrębnione z tests/test_shard09_f0451_totals.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-pulapka-kat'


def test_valid_full():
    valid = ('Nie — dany program daje tylko 180° zamiast 360°: kwadrat wymaga skrętu '
             '90° na bok, łącznie 360° w poprawionej wersji.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0

