"""test_0431_replay_same_positive_insert_changes_sum — wyodrębnione z tests/test_audit_replay_0111_0138.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import sqlite3

def test_replay_same_positive_insert_changes_sum():
    db=sqlite3.connect(':memory:');db.execute('create table t (amount integer)')
    db.execute('insert into t values (10)'); assert db.execute('select sum(amount) from t').fetchone()[0]==10
    db.execute('insert into t values (10)'); assert db.execute('select sum(amount) from t').fetchone()[0]==20

