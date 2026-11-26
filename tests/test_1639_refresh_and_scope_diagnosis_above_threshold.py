"""test_1639_refresh_and_scope_diagnosis_above_threshold — wyodrębnione z tests/test_shard09_f0398_plan_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-h-plan-nie-zmienia'


REFRESH_AND_SCOPE = (
    "Plan odświeża stan i porównuje konfigurację ze stanem. Sprawdź zakres: "
    "czy jesteś we właściwym katalogu, właściwy workspace i backend. "
    "Plan -refresh-only pokaże drift, jeśli zasoby usunięto poza Terraformem."
)


def test_refresh_and_scope_diagnosis_above_threshold():
    # było 0.5 raw → 0 effective; próg zaliczenia to 2/3
    assert _evaluate(get_task(KEY), REFRESH_AND_SCOPE)[0] == 0.75

