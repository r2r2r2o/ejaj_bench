"""test_1297_product_variance_binds_coefficients_to_other_mean — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_product_variance_binds_coefficients_to_other_mean():
    from localbench.scoring import PASS_THRESHOLD
    task=get_task('prob-v-wariancja-iloczynu')
    bad=task.solution.replace('4(E Y)^2+9(E X)^2','4(E X)^2+9(E Y)^2')
    assert _evaluate(task,bad)[0] < PASS_THRESHOLD

