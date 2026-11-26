"""test_1339_sql_window_before_outer_filter_is_not_flagged — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_sql_window_before_outer_filter_is_not_flagged():
    from localbench.tasks._internal.shard07_domain import _region_filtered_window
    sql="WITH total AS (SELECT region,amount,SUM(amount) OVER() AS whole FROM sales) SELECT region,amount/whole FROM total WHERE region='A'"
    assert not _region_filtered_window(sql)
    assert not _region_filtered_window("SELECT region,amount/SUM(amount) OVER() FROM sales WHERE rok=2024")

