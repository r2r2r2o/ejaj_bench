"""test_1842_fixed_side_no_credit — wyodrębnione z tests/test_shard09_f0455_invariants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3


FIXED_SIDE = ('to schodki :n :bok\n if :n > 0 [\n fd :bok\n rt 90\n'
              ' schodki :n - 1 :bok\n ]\nend\nschodki 6 50')


def test_fixed_side_no_credit():
    assert _evaluate(get_task('logo-v-dwiesciezny-prostokat'), FIXED_SIDE)[0] < PASS

