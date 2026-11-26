"""test_1090_0081_0082_correct_reference_claims — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0081_0082_correct_reference_claims():
    coin = get_task('wzorce-falszywy-wzorzec')
    assert 'setek/tysięcy' not in coin.expect
    assert '12 reszek z 20' in coin.expect
    observer = get_task('wzorce-v-obserwator-ktory-nie-odsubskrybowuje')
    assert 'nieosiągalny cykl' in observer.solution
    assert 'korzenia' in observer.solution
    assert 'którego gc nie zbierze' not in observer.solution.lower()
    assert _evaluate(observer, observer.solution)[0] == 1

