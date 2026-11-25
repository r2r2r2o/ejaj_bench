"""Regresja F0398: plan porównuje z ODŚWIEŻONYM stanem; pusty stan nie tłumaczy.

Stara referencja ('porównuje ze stanem, a nie z rzeczywistością; pusty stan →
No changes') była błędna: normalny plan robi refresh, a pusty stan przy
deklarującej konfiguracji dałby '+ create'. Nowa: zakres (katalog/workspace/
backend) + refresh/drift + odrzucenie tezy o pustym stanie.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'terraform-h-plan-nie-zmienia'
REFRESH_AND_SCOPE = (
    "Plan odświeża stan i porównuje konfigurację ze stanem. Sprawdź zakres: "
    "czy jesteś we właściwym katalogu, właściwy workspace i backend. "
    "Plan -refresh-only pokaże drift, jeśli zasoby usunięto poza Terraformem."
)
OLD_REFERENCE = (
    "Terraform porównuje konfigurację z PLIKIEM STANU, a nie z rzeczywistością — jeśli "
    "stan jest PUSTY albo wskazuje INNY BACKEND/workspace, to nie wie o zasobach i "
    "uważa, że nie ma nic do zmiany. Sprawdzenie: terraform state list, "
    "terraform refresh (albo plan -refresh-only) pokaże DRIFT, a terraform "
    "import wprowadzi istniejące zasoby do stanu."
)

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_refresh_and_scope_diagnosis_above_threshold():
    # było 0.5 raw → 0 effective; próg zaliczenia to 2/3
    assert _evaluate(get_task(KEY), REFRESH_AND_SCOPE)[0] == 0.75

def test_old_reference_loses_discriminator_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.75

def test_empty_state_alone_collapses():
    t = get_task(KEY)
    ans = 'Stan jest pusty, więc terraform nie wie o zasobach i nie widzi zmian.'
    assert _evaluate(t, ans)[0] == 0.25
