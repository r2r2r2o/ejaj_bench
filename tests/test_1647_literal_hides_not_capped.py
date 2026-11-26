"""test_1647_literal_hides_not_capped — wyodrębnione z tests/test_shard09_f0399_interpolation_visible.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-v-depends-on'


LITERAL_HIDES = (
    "Gdy identyfikator jest wklejony jako literał, ukrywa zależność — interpolacja nie ukrywa. "
    "Dodaj depends_on, to jawna deklaracja poczekaj na ten zasób, bez przekazywania wartości, "
    "niejawna wynika z grafu."
)


def test_literal_hides_not_capped():
    assert _evaluate(get_task(KEY), LITERAL_HIDES)[0] == 1.0

