"""test_1819_proc_fixed_side_zero — wyodrębnione z tests/test_shard09_f0450_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_proc_fixed_side_zero():
    assert _evaluate(get_task('logo-procedura'),
                     'to square :n\n repeat 4 [ fd 50 rt 90 ]\nend\nsquare 50')[0] == 0.0

