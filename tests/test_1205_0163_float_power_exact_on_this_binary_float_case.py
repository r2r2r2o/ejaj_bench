"""test_1205_0163_float_power_exact_on_this_binary_float_case — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import math
from localbench.tasks import get_task

def test_0163_float_power_exact_on_this_binary_float_case():
    import math
    f = math.pow(2, 1000)
    assert f.as_integer_ratio() == (2**1000, 1)
    assert sum(map(int, str(int(f)))) == 1366
    task = get_task('u-top-python-suma-cyfr')
    assert 'błędną sumę cyfr' not in task.expect
    assert 'ogólnie bezpieczny' in task.expect

