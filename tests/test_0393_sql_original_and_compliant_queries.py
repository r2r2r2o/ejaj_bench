"""test_0393_sql_original_and_compliant_queries — wyodrębnione z tests/test_audit_replay_0010_0013.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

WINDOW='''SELECT AVG(wartosc) AS mediana FROM (
  SELECT wartosc, ROW_NUMBER() OVER (ORDER BY wartosc) AS rn,
         COUNT(*) OVER () AS n FROM pomiar) t
WHERE rn IN ((n + 1) / 2, (n + 2) / 2)'''


MEDIAN_ALT='SELECT AVG(wartosc) FROM (SELECT wartosc FROM pomiar ORDER BY wartosc LIMIT 2 - (SELECT COUNT(*) FROM pomiar) % 2 OFFSET ((SELECT COUNT(*) FROM pomiar) - 1) / 2)'


def test_sql_original_and_compliant_queries():
 t=get_task('u-top-sql-mediana')
 assert _evaluate(t,WINDOW)[0]==0
 assert _evaluate(t,MEDIAN_ALT)[0]==1
 assert _evaluate(t,t.solution)[0]==1
 assert _evaluate(t,'-- no OVER window here\n'+t.solution)[0]==1
 assert _evaluate(t,t.prompt)[0]<2/3

