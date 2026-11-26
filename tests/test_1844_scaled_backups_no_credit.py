"""test_1844_scaled_backups_no_credit — wyodrębnione z tests/test_shard09_f0455_invariants.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3


SCALED_BACK = ('to drzewo :n :d\n if :n > 0 [\n fd :d\n'
               ' lt 30 drzewo :n - 1 :d * 0.7 pu bk :d * 0.7 pd\n'
               ' rt 60 drzewo :n - 1 :d * 0.7 pu bk :d * 0.7 pd\n'
               ' lt 30\n ]\nend\ndrzewo 4 60')


def test_scaled_backups_no_credit():
    assert _evaluate(get_task('logo-u-drzewo-binarne'), SCALED_BACK)[0] < PASS

