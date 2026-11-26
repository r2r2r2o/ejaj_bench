"""test_0012_valid_atomic_protocol_example — wyodrębnione z tests/test_audit_atomic_files.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_valid_atomic_protocol_example():
    t=get_task('kod-u-atomowy-zapis-wielu-plikow')
    assert _evaluate(t,t.solution)[0]==1

