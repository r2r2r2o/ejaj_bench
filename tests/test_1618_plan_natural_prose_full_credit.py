"""test_1618_plan_natural_prose_full_credit — wyodrębnione z tests/test_shard09_f0394_terraform_prose.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

PLAN_PROSE = (
    "Wymiana instancji oznacza przestój, a upgrade silnika też może przerwać dostęp do bazy. "
    "Przed zastosowaniem zrobię backup i zweryfikuję odtworzenie. "
    "Zmianę zaplanuję w oknie technicznym w nocy."
)


def test_plan_natural_prose_full_credit():
    assert _evaluate(get_task('tf-plan-review'), PLAN_PROSE)[0] == 1.0

