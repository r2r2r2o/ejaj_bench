"""test_1800_valid_not_determined — wyodrębnione z tests/test_shard09_f0445_covariance.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-vhard-2-pulapka-kowariancji'


VALID = ('Zmienną zakłócającą jest temperatura (upał, wspólna przyczyna). Z rocznego r = 0,9 '
         'nie wynika letnie r: w zależności od danych lato może dać dowolny znak, +1 albo '
         '−1. Lato nie ustala temperatury, więc zmienność w lecie zostaje.')


def test_valid_not_determined():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0

