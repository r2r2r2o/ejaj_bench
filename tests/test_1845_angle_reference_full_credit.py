"""test_1845_angle_reference_full_credit — wyodrębnione z tests/test_shard09_f0456_heading_position.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_angle_reference_full_credit():
    t = get_task('logo-h-kat-zewnetrzny')
    assert _evaluate(t, t.solution or '')[0] == 1.0

