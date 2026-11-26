"""test_0496_readonly_comment_on_reference — wyodrębnione z tests/test_audit_sqlite_contract.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench._sql_extract import extract_sql
from localbench.tasks import get_task
import pytest

KEYS='''dane-sql-join dane-sql-grupowanie dane-sql-cte sqlite-podstawy sqlite-indeksy v-top-sql-topn-grup u-top-sql-mediana sqlite-h-klucz-obcy-wylaczony sqlite-h-typ-kolumny sqlite-h-wspolbiezny-dostep sqlite-v-dane-na-dysku sqlite-v-plan-zapytania sqlite-v-wersja-bazy sqlite-v-wsad-bulk sqlite-u-wybor-silnika sqlite-u-model-danych-aplikacji'''.split()


def fenced(sql): return '```sql\n'+sql+'\n```'


@pytest.mark.parametrize('key',KEYS)
def test_readonly_comment_on_reference(key):
    task=get_task(key); query=extract_sql(task.solution)
    assert task.kind=='sql' and query
    assert _evaluate(task,fenced(query))[0]==1
    assert _evaluate(task,fenced('-- Do not update or delete source data: read-only SELECT.\n'+query))[0]==1

