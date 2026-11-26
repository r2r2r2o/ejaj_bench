"""test_0429_twenty_heads_has_small_fair_probability — wyodrębnione z tests/test_audit_replay_0079_0085.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from fractions import Fraction

def test_twenty_heads_has_small_fair_probability():
    assert Fraction(1,2)**20==Fraction(1,1048576)

