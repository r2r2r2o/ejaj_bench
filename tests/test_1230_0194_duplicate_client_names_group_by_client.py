"""test_1230_0194_duplicate_client_names_group_by_client — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
pytestmark = [pytest.mark.toolchain]

def test_0194_duplicate_client_names_group_by_client():
    task = get_task('pg-agregacja-having')
    old = ('SELECT k.imie, sum(z.kwota) AS suma FROM klienci k '
           'JOIN zamowienia z ON z.klient_id = k.id GROUP BY k.imie '
           'HAVING sum(z.kwota) > 200 ORDER BY suma DESC')
    assert _evaluate(task, '```sql\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```sql\n' + old + '\n```')[0] == 0
    assert task.sql_expected == [('Bob', 450.0), ('Ala', 350.0), ('Ala', 300.0)]

