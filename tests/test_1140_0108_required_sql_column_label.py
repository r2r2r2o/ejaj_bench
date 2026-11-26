"""test_1140_0108_required_sql_column_label — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,alternative', [
    ('sqlite-u-wybor-silnika', 'SELECT konto,TOTAL(kwota) AS stan FROM operacje WHERE ts<=40 GROUP BY konto ORDER BY konto'),
    ('sqlite-u-model-danych-aplikacji', 'SELECT o.konto,o.ts,(SELECT SUM(p.kwota) FROM operacje p WHERE p.konto=o.konto AND (p.ts<o.ts OR (p.ts=o.ts AND p.id<=o.id))) AS stan FROM operacje o ORDER BY o.konto,o.ts,o.id'),
])
def test_0108_required_sql_column_label(key, alternative):
    task = get_task(key)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, alternative)[0] == 1
    assert _evaluate(task, task.solution.replace('AS stan', 'AS saldo'))[0] == 0
    assert _evaluate(task, task.solution.replace('AS stan', 'AS "stan"'))[0] == 1

