"""test_0424_original_water_jug_sequence — wyodrębnione z tests/test_audit_replay_0042_0068.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_original_water_jug_sequence():
    five=three=0
    five=5
    transfer=min(five,3-three);five-=transfer;three+=transfer
    three=0
    transfer=min(five,3-three);five-=transfer;three+=transfer
    five=5
    transfer=min(five,3-three);five-=transfer;three+=transfer
    assert (five,three)==(4,3)

