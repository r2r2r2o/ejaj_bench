"""test_1646_explicit_false_claim_capped — wyodrębnione z tests/test_shard09_f0399_interpolation_visible.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-v-depends-on'


def test_explicit_false_claim_capped():
    ans = "Interpolacja w heredocu ukrywa zależność, więc trzeba dodać depends_on żeby wymusić kolejność."
    assert _evaluate(get_task(KEY), ans)[0] <= 0.5

