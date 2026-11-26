"""test_1452_historical_guard_alone_allows_approximate_date_and_new_order — wyodrębnione z tests/test_shard08_domain_bindings_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_historical_guard_alone_allows_approximate_date_and_new_order():
 from localbench.tasks._internal.shard08_semantic import historical_binding
 check=historical_binding(lambda *_:(1.,''))
 answer='Konstantynopol 1453 XV, druk 1455 XV, Kolumb 1492 XV, rewolucja 1789 XVIII.'
 assert check(answer)[0]==1

