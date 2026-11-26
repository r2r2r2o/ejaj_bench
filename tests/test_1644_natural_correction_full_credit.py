"""test_1644_natural_correction_full_credit — wyodrębnione z tests/test_shard09_f0399_interpolation_visible.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-v-depends-on'


CORRECTION = (
    "Interpolacja w heredocu nie ukrywa zależności, to zwykłe odniesienie widoczne dla grafu. "
    "Niejawna zależność wynika z grafu. Jawne depends_on wymusza kolejność tylko gdy ID jest "
    "literałem wklejonym jako tekst albo pochodzi spoza konfiguracji. Różnica: jawna to "
    "deklaracja poczekaj na ten zasób, bez przekazywania wartości."
)


def test_natural_correction_full_credit():
    assert _evaluate(get_task(KEY), CORRECTION)[0] == 1.0

