"""test_0423_bayesian_probability — wyodrębnione z tests/test_audit_replay_0042_0068.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from fractions import Fraction

def test_bayesian_probability():
    prevalence=Fraction(1,100);sensitivity=Fraction(99,100);specificity=Fraction(95,100)
    value=prevalence*sensitivity/(prevalence*sensitivity+(1-prevalence)*(1-specificity))
    assert value==Fraction(1,6) and round(float(value)*100,1)==16.7

