"""test_0418_bitwise_operators_bound_to_labels — wyodrębnione z tests/test_audit_replay_0029_0062.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""


def test_bitwise_operators_bound_to_labels():
    x=0b1011;y=0b0110
    assert (x&y,x|y,x^y,x<<1)==(2,15,13,22)

