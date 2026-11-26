"""test_0459_pipefail_rightmost_alternatives — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('text',[
 'Domyślnie decyduje ostatni etap, a pipefail zwraca status najbardziej z prawej polecenia, które zakończyło się błędem; jeśli żaden nie zawiódł, zwraca zero.',
 'Domyślnie ostatni etap. Z pipefail decyduje pierwszy od prawej niezerowy status, a przy samych sukcesach zero.',
])
def test_pipefail_rightmost_alternatives(text):
    assert _evaluate(get_task('tool-u-pipefail-kod-wyjscia'),text)[0]>=2/3

