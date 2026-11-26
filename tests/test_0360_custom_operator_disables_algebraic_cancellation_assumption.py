"""test_0360_custom_operator_disables_algebraic_cancellation_assumption — wyodrębnione z tests/test_audit_pglite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.native_ext import pg_runner_path
import pytest
import shutil

pytestmark=pytest.mark.skipif(not shutil.which('node') or not pg_runner_path(), reason='PGlite/Node nie zainstalowany')


def test_custom_operator_disables_algebraic_cancellation_assumption():
    from localbench.native_ext import _run_postgres_impl
    setup=('CREATE SCHEMA custom; '
        'CREATE FUNCTION custom.myadd(integer,integer) RETURNS integer '
        'LANGUAGE plpgsql VOLATILE AS $$ BEGIN RETURN $1 OPERATOR(pg_catalog.+) $2; END $$; '
        'CREATE OPERATOR custom.+ (LEFTARG=integer, RIGHTARG=integer, FUNCTION=custom.myadd); '
        'SET search_path TO custom,pg_catalog;')
    answer=('SELECT v.n + (dummy % 2) - (dummy % 2) AS n '
        'FROM (VALUES (2),(4),(6),(8),(10)) v(n) '
        'CROSS JOIN generate_series(1,1) dummy ORDER BY n')
    result=_run_postgres_impl(answer,setup,[(2,),(4,),(6,),(8,),(10,)],
        required_columns={0:'n'},require_series=True)
    assert result['passed'],result

