"""test_1323_olap_sql_ratio_of_same_filtered_sums_is_not_company_share — wyodrębnione z tests/test_shard07_deep_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_olap_sql_ratio_of_same_filtered_sums_is_not_company_share():
    task=get_task('olap-u-współczynnik-u-dynamiczny')
    intro='Mianownik liczymy przed filtr region, użyj CTE bez filtra i nie 100%. SQL:\n'
    bad=intro+"```sql\nSELECT 100.0 * SUM(kwota) / SUM(kwota) AS udzial FROM sprzedaz WHERE region = 'PL';\n```"
    score,detail=_evaluate(task,bad)
    assert score < PASS_THRESHOLD, detail
    good=intro+"```sql\nWITH t AS (SELECT region, kwota, SUM(kwota) OVER () calosc FROM sprzedaz) SELECT 100.0 * SUM(kwota) / MAX(calosc) FROM t WHERE region='PL';\n```"
    score,detail=_evaluate(task,good)
    assert score==1,detail

