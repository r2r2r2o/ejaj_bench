"""test_1813_old_nesw_reference_zero — wyodrębnione z tests/test_shard09_f0449_dashes.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-kreski'


OLD_REF = 'repeat 4 [ pu fd 50 pd fd 10 pu fd 40 rt 90 ]'


def test_old_nesw_reference_zero():
    assert _evaluate(get_task(KEY), OLD_REF)[0] == 0.0

