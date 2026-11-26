"""test_0391_f0005_order_and_requested_lines — wyodrębnione z tests/test_audit_replay_0001_0012.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',['2004 / 1989 / 1969','2004\n1989\n1970','2004 r.\n1989\n1969','2004\n1989\n1969\nkomentarz'])
def test_f0005_order_and_requested_lines(answer):
    assert _evaluate(get_task('wiedza-daty'),answer)[0]==0

