"""test_1839_valid_lt_direction — wyodrębnione z tests/test_shard09_f0454_octagon_comment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'logo-h-wielokat-wewnetrzny'


def test_valid_lt_direction():
    valid = ('to osmiokat :bok\n repeat 8 [fd :bok lt 45]\nend\n'
             '; wewnętrzny 135, więc skręt lt o 45.')
    assert _evaluate(get_task(KEY), valid)[0] == 1.0

