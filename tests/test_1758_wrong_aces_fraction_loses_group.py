"""test_1758_wrong_aces_fraction_loses_group — wyodrębnione z tests/test_shard09_f0435_wrong_alternatives.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

V = ('Błąd: drugie losowanie nie jest z pełnej talii. Po pierwszym asie zostały trzy asy i ubyła karta, '
     'więc wynik to {v}, co jest mniejsze niż 1/169. Kolejność losowania drugiej karty ma znaczenie.')


def test_wrong_aces_fraction_loses_group():
    t = get_task('prawd-v-bez-zwracania-i-wzor')
    assert t is not None and t.solution
    assert _evaluate(t, V.format(v='4/2652'))[0] < PASS_THRESHOLD
    assert _evaluate(t, V.format(v='1/221'))[0] == 1.0
    assert _evaluate(t, t.solution)[0] == 1.0

