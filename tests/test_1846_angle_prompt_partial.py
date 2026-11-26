"""test_1846_angle_prompt_partial — wyodrębnione z tests/test_shard09_f0456_heading_position.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

PASS = 2 / 3


def test_angle_prompt_partial():
    t = get_task('logo-h-kat-zewnetrzny')
    assert _evaluate(t, t.prompt or '')[0] < PASS

