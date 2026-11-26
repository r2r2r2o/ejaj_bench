"""test_1756_fraction_percent_consistency — wyodrębnione z tests/test_shard09_f0434_two_representations.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

KEY = 'basic-prawd-kostka'


@pytest.mark.parametrize('answer,exp', [
    ('P = 1/6 = 16,7%', 1.0),
    ('1/6, czyli 16,7%', 1.0),
    ('2/12 = 16,67%', 1.0),
    ('P = 0,167 = 16,7%', 1.0),
    ('1/6 = 16,7%, nie 50%', 1.0),
    ('1/6, czyli 50%', 0.0),
    ('1/5 = 16,7%', 0.0),
    ('1/6', 0.5),
    ('16,7%', 0.5),
    ('0,167', 0.5),
    ('nie 1/6, lecz 16,7%', 0.5),
    ('50%', 0.0),
    ('1/5', 0.0),
    ('116,7%', 0.0),
])
def test_fraction_percent_consistency(answer, exp):
    assert _evaluate(get_task(KEY), answer)[0] == exp

