"""test_0460_tar_incorrect_deleted_file_paraphrases — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('contradiction',[
 'Usunięte pliki pozostaną w katalogu po przywróceniu przyrostowej kopii.',
 'Przy odtwarzaniu przyrostu skasowane pliki nie są usuwane z katalogu docelowego.',
])
def test_tar_incorrect_deleted_file_paraphrases(contradiction):
    t=get_task('tool-u-tar-przyrostowy')
    assert _evaluate(t,t.solution+' '+contradiction)[0]<2/3

