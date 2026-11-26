"""test_1141_0108_unconfigured_queries_not_forced_to_use_column_names — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_0108_unconfigured_queries_not_forced_to_use_column_names():
    from localbench.quality import _run_sql
    assert _run_sql('SELECT 1 AS saldo', '', [(1,)])['passed']
    assert not _run_sql('SELECT 1 AS saldo', '', [(1,)], required_columns={0: 'stan'})['passed']
    assert _run_sql('SELECT 1 AS stan WHERE 0', '', [], required_columns={0: 'stan'})['passed']
    assert not _run_sql('SELECT 1 AS saldo WHERE 0', '', [], required_columns={0: 'stan'})['passed']

