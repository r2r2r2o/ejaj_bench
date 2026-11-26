"""test_0387_f0001_original_and_current_rates_are_distinct — wyodrębnione z tests/test_audit_replay_0001_0012.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from fractions import Fraction
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_f0001_original_and_current_rates_are_distinct():
    assert 1/(Fraction(1,6)+Fraction(1,12)-Fraction(1,8))==8
    assert 1/(Fraction(1,6)+Fraction(1,12)-Fraction(1,9))==Fraction(36,5)
    t=get_task('rozum-zbiornik')
    assert 'w 9 godzin' in t.prompt
    assert _evaluate(t,'7,2 godziny')[0]==1
    assert _evaluate(t,'8 godzin')[0]==0

