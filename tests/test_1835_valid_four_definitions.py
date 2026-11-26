"""test_1835_valid_four_definitions — wyodrębnione z tests/test_shard09_f0452_basics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-podstawy'


def test_valid_four_definitions():
    valid = ('fd: ruch do przodu o daną liczbę kroków. rt: skręt w prawo o dany kąt. '
             'pu: podniesienie pióra, tryb bez rysowania. pd: opuszczenie pióra, tryb '
             'z rysowaniem.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0

