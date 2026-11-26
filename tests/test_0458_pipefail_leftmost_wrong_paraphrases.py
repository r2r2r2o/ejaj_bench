"""test_0458_pipefail_leftmost_wrong_paraphrases — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('text',[
 'Kod potoku pochodzi z ostatniego etapu; set -o pipefail zwraca kod pierwszego od lewej etapu zakończonego błędem.',
 'Bez pipefail zwraca status ostatniego. Z set -o pipefail zwraca status pierwszego polecenia, które zakończyło się błędem.',
])
def test_pipefail_leftmost_wrong_paraphrases(text):
    assert _evaluate(get_task('tool-u-pipefail-kod-wyjscia'),text)[0]<2/3

