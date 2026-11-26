"""test_1811_disconnected_square_zero — wyodrębnione z tests/test_shard09_f0448_polygon_continuity.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

DISCONNECTED = '```logo\nfd 100 rt 90 pu fd 50 pd fd 100 rt 90 fd 100 rt 90 pu fd 50 pd fd 100\n```'


def test_disconnected_square_zero():
    # 4 boki po 100, kąty 90°, koniec = początek — ale dwie przerwy po 50.
    assert _evaluate(get_task('logo-kwadrat'), DISCONNECTED)[0] == 0.0

