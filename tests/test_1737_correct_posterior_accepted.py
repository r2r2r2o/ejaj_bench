"""test_1737_correct_posterior_accepted — wyodrębnione z tests/test_shard09_f0426_bayes_machines.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'prob-bayes-maszyny'


def test_correct_posterior_accepted():
    t = get_task(KEY)
    assert _evaluate(t, 'P(B|wadliwa) = 10/13')[0] == 1.0
    assert _evaluate(t, 'P(B|wadliwa) = 20/26')[0] == 1.0
    assert _evaluate(t, 'P(B|wadliwa) = 0,7692')[0] == 1.0

