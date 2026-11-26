"""test_1825_var_mixed_side_zero — wyodrębnione z tests/test_shard09_f0450_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_var_mixed_side_zero():
    assert _evaluate(get_task('logo-zmienna'),
                     'make "n 60\nfd :n rt 90 fd 60 rt 90 fd :n rt 90 fd 60 rt 90')[0] == 0.0

