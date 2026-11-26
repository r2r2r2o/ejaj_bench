"""test_0356_shadowed_immutable_catalog_name_is_not_treated_as_builtin — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_shadowed_immutable_catalog_name_is_not_treated_as_builtin():
    # Direct runner with trusted temporary setup: an EXPLAIN plan may omit the
    # schema of a user function on search_path. It must not be identified as
    # the immutable pg_catalog.lcm merely by its name.
    from localbench.native_ext import _run_postgres_impl
    setup=('CREATE SCHEMA custom; '
        'CREATE FUNCTION custom.lcm(integer,integer) RETURNS integer '
        'LANGUAGE plpgsql VOLATILE AS $$ BEGIN RETURN $1; END $$; '
        'SET search_path TO custom,pg_catalog;')
    answer=('SELECT v.n + lcm(dummy,1) - lcm(dummy,1) AS n '
        'FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
        'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    result=_run_postgres_impl(answer,setup,[(2,),(4,),(6,),(8,),(10,)],
        required_columns={0:'n'},require_series=True)
    assert result['passed'], result

