"""test_0425_logic_examples_independent — wyodrębnione z tests/test_audit_replay_0042_0068.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_logic_examples_independent():
    assert 2**3-1==7 and 2**4-1==15
    # 6 nie jest podzielne przez 4; 6 jest podzielne przez 2: występuje kontrprzykład.
    assert 6%4!=0 and 6%2==0

