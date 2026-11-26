"""test_0394_further_data_reject_constant_and_odd_only — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 'SELECT 30',
 'SELECT wartosc FROM pomiar ORDER BY wartosc LIMIT 1 OFFSET ((SELECT COUNT(*) FROM pomiar)-1)/2',
])
def test_further_data_reject_constant_and_odd_only(answer):
 assert _evaluate(get_task('u-top-sql-mediana'),answer)[0]==0

