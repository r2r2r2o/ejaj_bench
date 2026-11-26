"""test_1821_tree_straight_line_zero — wyodrębnione z tests/test_shard09_f0450_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_tree_straight_line_zero():
    linia = ('to atrapa :n\n fd :n\nend\nmake "n 10\n'
             'rt 55 repeat 3 [ fd 10 ] repeat 3 [ bk 10 ]')
    assert _evaluate(get_task('logo-rekurencja'), linia)[0] == 0.0

