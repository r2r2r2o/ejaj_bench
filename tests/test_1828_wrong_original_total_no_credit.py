"""test_1828_wrong_original_total_no_credit — wyodrębnione z tests/test_shard09_f0451_totals.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-pulapka-kat'


PASS = 2 / 3


def test_wrong_original_total_no_credit():
    wrong = ('Nie — program obraca się łącznie o 360 stopni, a kwadrat wymaga '
             'skrętu 90 stopni na bok.')
    assert _evaluate(get_task(KEY), wrong)[0] < PASS

