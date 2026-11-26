"""test_1796_valid_no_reversal — wyodrębnione z tests/test_shard09_f0444_berkeley.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'stat-vhard-1-berkeley'


VALID = ('Na A: mężczyźni 60%, kobiety 50% — kierunek A faworyzuje mężczyzn. Na B: kobiety '
         '40%, mężczyźni 10% — kierunek B faworyzuje kobiety. Łącznie remis 43,3% do 43,3%. '
         'Warstwy idą w przeciwnych kierunkach, więc to nie jest klasyczne odwrócenie '
         'Simpsona — agregacja daje remis, brak odwrócenia.')


def test_valid_no_reversal():
    assert _evaluate(get_task(KEY), VALID)[0] == 1.0

