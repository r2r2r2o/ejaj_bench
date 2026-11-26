"""test_1784_posterior_reading_no_credit_a — wyodrębnione z tests/test_shard09_f0441_pvalue.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

A = 'stat-p-wartosc'


PASS = 2 / 3


WRONG_A = ('p = 0,03 oznacza, że hipoteza zerowa H0 jest prawdziwa z prawdopodobieństwem 97% '
           '— tylko 3% szans, że wynik to przypadek. Efekt jest więc duży i ważny, wielkość '
           'efektu potwierdza wynik istotny przy alfa 0,05 z próby.')


def test_posterior_reading_no_credit_a():
    assert _evaluate(get_task(A), WRONG_A)[0] < PASS

