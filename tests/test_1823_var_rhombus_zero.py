"""test_1823_var_rhombus_zero — wyodrębnione z tests/test_shard09_f0450_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_var_rhombus_zero():
    assert _evaluate(get_task('logo-zmienna'),
                     'make "n 60\nrepeat 2 [ fd :n rt 60 fd :n rt 120 ]')[0] == 0.0

