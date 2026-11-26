"""test_1771_sigma_bare_number_zero — wyodrębnione z tests/test_shard09_f0438_units_interval_tuple.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_sigma_bare_number_zero():
    assert _evaluate(get_task('stat-odchylenie'), 'Odchylenie wynosi 2,00.')[0] == 0.0

