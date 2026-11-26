"""test_1137_0105_sql_discriminating_fixtures — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,wrong,alternative', [
    ('sqlite-podstawy', 'SELECT imie,pensja FROM pracownicy WHERE pensja>=4000 ORDER BY pensja DESC', 'SELECT imie,pensja FROM pracownicy WHERE 4000<pensja ORDER BY pensja DESC'),
    ('sqlite-indeksy', "SELECT id FROM logi WHERE poziom IN ('WARN','ERROR') ORDER BY czas DESC LIMIT 3", 'SELECT id FROM logi ORDER BY czas DESC LIMIT 3 OFFSET 0'),
    ('sqlite-h-typ-kolumny', 'SELECT id,wartosc FROM pomiary WHERE CAST(wartosc AS REAL)>0 ORDER BY wartosc,id', "SELECT id,wartosc FROM pomiary WHERE typeof(wartosc)='integer' OR typeof(wartosc)='real' ORDER BY wartosc,id"),
    ('sqlite-v-wsad-bulk', 'SELECT poziom,id,MAX(czas) AS czas FROM logi GROUP BY poziom ORDER BY poziom', 'WITH ranked AS (SELECT poziom,id,czas,ROW_NUMBER() OVER (PARTITION BY poziom ORDER BY czas DESC,id DESC) AS rn FROM logi) SELECT poziom,id,czas FROM ranked WHERE rn=1 ORDER BY poziom'),
])
def test_0105_sql_discriminating_fixtures(key, wrong, alternative):
    task = get_task(key)
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, alternative)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

