"""test_0985_f0028_fraction_and_corrected_reference — wyodrębnione z tests/test_main_reference_runtime_replays.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from fractions import Fraction
from localbench.tasks import get_task

def test_f0028_fraction_and_corrected_reference():
    x=Fraction(1,1)/(Fraction(1,6)+Fraction(1,12)+Fraction(1,18))
    assert x==Fraction(36,11)
    assert (x-3)*60==Fraction(180,11)
    assert '≈ 3 h 16 min' in get_task('v-top-zbiornik-trzy-krany').expect

