"""test_1019_postgres_runner_requires_local_javascript_helper — wyodrębnione z tests/test_narzedzia.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pytest
pytestmark = [pytest.mark.toolchain]

def test_postgres_runner_requires_local_javascript_helper(monkeypatch, tmp_path):
    from localbench import native_ext

    monkeypatch.setattr(native_ext, "ROOT", str(tmp_path))
    pg = tmp_path / "tools" / "pg"
    (pg / "node_modules" / "@electric-sql" / "pglite").mkdir(parents=True)
    runner = pg / "run_sql.mjs"
    runner.touch()
    assert native_ext.pg_runner_path() is None

    (pg / "plan_polynomial.mjs").touch()
    assert native_ext.pg_runner_path() == str(runner)

