"""test_0609_sql_tasks_run_against_sqlite — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sql_tasks_run_against_sqlite():
    from localbench.tasks import get_tasks
    from localbench.quality import _run_sql

    task = get_tasks(keys=["dane-sql-join"])[0]
    assert task.kind == "sql" and task.sql_setup
    ok = _run_sql(task.solution, task.sql_setup, task.sql_expected)
    assert ok["passed"], ok["output"]
    # zapytanie modyfikujace musi byc odrzucone
    bad = _run_sql("DELETE FROM zamowienia", task.sql_setup, task.sql_expected)
    assert not bad["passed"]

