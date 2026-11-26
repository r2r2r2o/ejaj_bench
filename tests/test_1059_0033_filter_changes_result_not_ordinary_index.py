"""test_1059_0033_filter_changes_result_not_ordinary_index — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0033_filter_changes_result_not_ordinary_index():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    conn.executescript('CREATE TABLE t(x); INSERT INTO t VALUES (5),(7),(9);')
    original = conn.execute('SELECT sum(x) FROM t').fetchone()
    conn.execute('CREATE INDEX i ON t(x)')
    assert conn.execute('SELECT sum(x) FROM t').fetchone() == original
    conn.execute('DROP INDEX i')
    assert conn.execute('SELECT sum(x) FROM t').fetchone() == original
    task = get_task('debug-u-dwa-objawy-jedna-przyczyna')
    answer = ('Dodano filtr uprawnień odrzucający część rekordów, a jego kosztowna '
              'funkcja jest wykonywana osobno dla każdego rekordu. To obniża sumy '
              'i wydłuża czas. Porównaj dane wejściowe oraz profil wykonania.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1

