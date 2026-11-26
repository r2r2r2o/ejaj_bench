"""test_0389_f0012_weighted_average — wyodrębnione z tests/test_audit_replay_0001_0012.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from fractions import Fraction

def test_f0012_weighted_average():
    assert Fraction(10*4000+30*8000,40)==7000

