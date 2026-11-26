"""test_1804_valid_denominator_direction — wyodrębnione z tests/test_shard09_f0446_denominator.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-vhard-3-pulapka-sredniej'


VALID = ('Obie średnie dzielą tę samą sumę paragonów przez inny mianownik: klientów jest '
         'mniej niż transakcji, więc 120 zł to średnia na klienta, a 45 zł na transakcję. '
         'Mniejszy mianownik daje większą średnią.')


def test_valid_denominator_direction():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0

