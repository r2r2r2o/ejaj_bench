"""test_0390_f0004_strict_format_and_pairs — wyodrębnione z tests/test_audit_replay_0001_0012.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 'Australia: Canberra, Kanada: Ottawa, Brazylia: Brasília, Indie: New Delhi',
 'Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: New Delhi lub Mumbai',
 'Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: Canberra',
 'Australia: Canberra\nAustralia: Canberra\nKanada: Ottawa\nBrazylia: Brasília',
])
def test_f0004_strict_format_and_pairs(answer):
    assert _evaluate(get_task('wiedza-stolice'),answer)[0]==0

