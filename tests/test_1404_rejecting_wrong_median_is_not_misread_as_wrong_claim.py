"""test_1404_rejecting_wrong_median_is_not_misread_as_wrong_claim — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_rejecting_wrong_median_is_not_misread_as_wrong_claim():
    answer='Dla p=1/6, E=1/p=6. Mediana wynosi 4, a nie 5. Mediana nie wynosi 5. Długi ogon sprawia, że średnia jest większa.'
    score,detail=_evaluate(get_task('prob-h-oczekiwana-liczba-prob'),answer)
    assert score==1,detail

