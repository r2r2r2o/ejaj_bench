"""test_1108_0113_0114_diagnostic_uncertainty_and_absolute_threshold — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0113_0114_diagnostic_uncertainty_and_absolute_threshold():
    agg = get_task('anom-u-anomalia-z-agregacji')
    assert 'nie zakładaj ich niepełności' in agg.solution
    assert _evaluate(agg, agg.solution)[0] == 1
    assert _evaluate(agg, agg.prompt)[0] < .5
    drift = get_task('anomalie-v-zmiana-poziomu')
    assert 'próg wartości może' in drift.solution
    assert _evaluate(drift, drift.solution)[0] == 1
    assert _evaluate(drift, drift.prompt)[0] < .5

