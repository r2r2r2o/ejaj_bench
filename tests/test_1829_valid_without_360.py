"""test_1829_valid_without_360 — wyodrębnione z tests/test_shard09_f0451_totals.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-pulapka-kat'


def test_valid_without_360():
    valid = ('Nie — ten program po 4 bokach obróci się tylko o 180 stopni (4×45), '
             'a kwadrat wymaga skrętu 90 stopni na każdy bok.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0

