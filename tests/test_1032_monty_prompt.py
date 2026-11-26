"""test_1032_monty_prompt — wyodrębnione z tests/test_registry_shard07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from fractions import Fraction
from localbench.tasks import get_task

def test_monty_prompt():
 prompt=get_task('u-top-monty-hall').prompt
 for part in ('jednakowo prawdopodobny','zawsze otwiera','zawsze proponuje zmianę','równomiernie losowo'): assert part in prompt
 assert Fraction(1,1)/(1+Fraction(1,2))==Fraction(2,3)

