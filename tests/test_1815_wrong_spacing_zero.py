"""test_1815_wrong_spacing_zero — wyodrębnione z tests/test_shard09_f0449_dashes.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-kreski'


def test_wrong_spacing_zero():
    assert _evaluate(get_task(KEY), 'rt 90 repeat 4 [ pd fd 10 pu fd 20 ]')[0] == 0.0

