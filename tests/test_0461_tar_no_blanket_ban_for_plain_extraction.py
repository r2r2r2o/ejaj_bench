"""test_0461_tar_no_blanket_ban_for_plain_extraction — wyodrębnione z tests/test_audit_replay_0200_0217.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_tar_no_blanket_ban_for_plain_extraction():
    t=get_task('tool-u-tar-przyrostowy')
    answer=t.solution+' Przy zwykłej ekstrakcji nieprzyrostowej usunięte pliki pozostaną w katalogu.'
    assert _evaluate(t,answer)[0]>=2/3

