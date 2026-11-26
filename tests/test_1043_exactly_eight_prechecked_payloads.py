"""test_1043_exactly_eight_prechecked_payloads — wyodrębnione z tests/test_replay_63_precheck_witness.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from replay_fixtures import REPLAY_ROWS

KEYS={
 ('F0013','u-top-sql-mediana'), ('F0035','debug-kolejka'), ('F0054','logika-bitowe'),
 ('F0128','kod-statystyki'), ('F0128','edge-druga-najwieksza'), ('F0128','edge-float-sum'),
 ('F0162','u-top-python-suma-cyfr'), ('F0250','ds-topk-kod'),
}


CASES=[r for r in REPLAY_ROWS if (r['finding'],r['task']) in KEYS]


def test_exactly_eight_prechecked_payloads():
    assert len(CASES)==len(KEYS)==8
    assert {(r['finding'],r['task']) for r in CASES}==KEYS

