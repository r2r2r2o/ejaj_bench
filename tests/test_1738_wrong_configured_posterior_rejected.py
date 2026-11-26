"""test_1738_wrong_configured_posterior_rejected — wyodrębnione z tests/test_shard09_f0426_bayes_machines.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prob-bayes-maszyny'


def test_wrong_configured_posterior_rejected():
    assert _evaluate(get_task(KEY), 'P(B|wadliwa) = 2/13')[0] == 0.0

