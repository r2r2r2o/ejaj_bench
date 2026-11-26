"""test_1851_pen_false_360_rule_no_credit — wyodrębnione z tests/test_shard09_f0456_heading_position.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3


def test_pen_false_360_rule_no_credit():
    wrong = ('Grubość nie zmienia toru. Reguła domknięcia: suma kątów musi być '
             'wielokrotnością 360 stopni, dopiero wtedy kierunek wraca.')
    assert _evaluate(get_task('logo-h-grubosc-piora'), wrong)[0] < PASS

