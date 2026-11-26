"""test_0991_f0109_full_index_scan_is_not_no_index — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
import sqlite3

def test_f0109_full_index_scan_is_not_no_index():
    with sqlite3.connect(':memory:') as c:
        c.executescript('create table t (a text); create index ia on t(a); insert into t values (\'a\'),(\'ba\');')
        plan=' '.join(str(r[-1]) for r in c.execute("explain query plan select a from t where a like '%a%' order by a"))
    assert 'SCAN' in plan and 'USING COVERING INDEX' in plan
    assert 'SCAN USING COVERING INDEX' in get_task('sqlite-u-indeks-a-kolacja').solution

