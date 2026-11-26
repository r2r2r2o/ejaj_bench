"""test_0437_f0141_conversion_rate — wyodrębnione z tests/test_audit_replay_0141_0143.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from fractions import Fraction

def test_f0141_conversion_rate():
    assert Fraction(110,1200)<Fraction(100,1000)

