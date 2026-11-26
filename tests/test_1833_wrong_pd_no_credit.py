"""test_1833_wrong_pd_no_credit — wyodrębnione z tests/test_shard09_f0452_basics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-podstawy'


PASS = 2 / 3


def test_wrong_pd_no_credit():
    wrong = ('fd 50 — żółw idzie 50 kroków do przodu. rt 90 — obrót w prawo o 90 stopni. '
             'pu — pióro do góry, nie rysuje. pd — pióro do dołu, ale nadal nie rysuje, '
             'tylko przesuwa żółwia.')
    assert _evaluate(get_task(KEY), wrong)[0] < PASS

