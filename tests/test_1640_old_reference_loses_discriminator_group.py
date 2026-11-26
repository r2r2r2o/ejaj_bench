"""test_1640_old_reference_loses_discriminator_group — wyodrębnione z tests/test_shard09_f0398_plan_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-h-plan-nie-zmienia'


OLD_REFERENCE = (
    "Terraform porównuje konfigurację z PLIKIEM STANU, a nie z rzeczywistością — jeśli "
    "stan jest PUSTY albo wskazuje INNY BACKEND/workspace, to nie wie o zasobach i "
    "uważa, że nie ma nic do zmiany. Sprawdzenie: terraform state list, "
    "terraform refresh (albo plan -refresh-only) pokaże DRIFT, a terraform "
    "import wprowadzi istniejące zasoby do stanu."
)


def test_old_reference_loses_discriminator_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.75

