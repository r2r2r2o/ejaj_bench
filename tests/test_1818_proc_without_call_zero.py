"""test_1818_proc_without_call_zero — wyodrębnione z tests/test_shard09_f0450_contracts.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_proc_without_call_zero():
    assert _evaluate(get_task('logo-procedura'),
                     'to square :n\n repeat 4 [ fd :n rt 90 ]\nend')[0] == 0.0

