"""test_1338_sql_window_after_region_filter_is_not_global_denominator — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_sql_window_after_region_filter_is_not_global_denominator():
    bad='Mianownik dla firmy przed filtr regionu, CTE; błędna wersja bez podzapytania daje 100%.\n```sql\nSELECT region, SUM(amount) / SUM(SUM(amount)) OVER () FROM sales WHERE region = \'A\' GROUP BY region;\n```'
    assert score('olap-u-współczynnik-u-dynamiczny',bad) < PASS_THRESHOLD

