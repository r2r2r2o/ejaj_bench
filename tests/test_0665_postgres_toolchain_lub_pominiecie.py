"""test_0665_postgres_toolchain_lub_pominiecie — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import pytest
pytestmark = [pytest.mark.toolchain]

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_postgres_toolchain_lub_pominiecie():
    """PostgreSQL: prawdziwy silnik (PGlite) albo ToolchainMissing."""
    from localbench.native_ext import ToolchainMissing, pg_runner_path, run_postgres

    setup = "CREATE TABLE t(x int); INSERT INTO t VALUES (1),(2),(3);"
    try:
        res = run_postgres("SELECT sum(x) FROM t", setup, [(6,)])
    except ToolchainMissing:
        assert pg_runner_path() is None
        return
    assert res["passed"], res["output"]
    # zapytanie modyfikujące musi być odrzucone (zadanie ma tylko czytać)
    res_bad = run_postgres("DELETE FROM t", setup, [])
    assert not res_bad["passed"]

