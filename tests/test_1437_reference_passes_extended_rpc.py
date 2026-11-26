"""test_1437_reference_passes_extended_rpc — wyodrębnione z tests/test_shard08_code_rpc_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key', ['clean-bledy','clean-refactor','solid-ocp','mat-det-kod','mat-mnozenie-kod','xml-parse'])
def test_reference_passes_extended_rpc(key):
 t=get_task(key)
 assert _evaluate(t,t.solution)[0]==1

