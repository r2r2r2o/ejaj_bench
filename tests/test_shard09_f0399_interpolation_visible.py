"""Regresja F0399: interpolacja ${...} nie ukrywa zależności; ukrywa literał.

Stara referencja ('interpolacja w niepowiązanym polu → zależność znika') była
błędna, a prompt sugerował fałszywą premisę. Nowa: prompt mówi o LITERALE,
6 grup (w tym widoczność interpolacji i literał/spoza-konfiguracji) + cap 0.5
na jawną tezę 'interpolacja/heredoc ukrywa zależność'.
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
OLD_REFERENCE = (
    "Terraform buduje GRAF zależności z jawnych ODNIESIEŃ w konfiguracji — jeśli atrybut zasobu "
    "jest użyty bezpośrednio, zależność jest NIEJAWNA i kolejność wynika z grafu. Gdy identyfikator "
    "jest wklejony do szablonu tekstowego (heredoc, interpolacja w niepowiązanym polu), zależność "
    "znika i Terraform może utworzyć zasób PRZED tym, od którego zależy. Wtedy trzeba wymusić "
    "zależność JAWNIE przez depends_on. Różnica: niejawna jest precyzyjniejsza i sama się aktualizuje, "
    "jawna to deklaracja poczekaj na ten zasób, bez przekazywania wartości."
)
LITERAL_HIDES = (
    "Gdy identyfikator jest wklejony jako literał, ukrywa zależność — interpolacja nie ukrywa. "
    "Dodaj depends_on, to jawna deklaracja poczekaj na ten zasób, bez przekazywania wartości, "
    "niejawna wynika z grafu."
)

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_prompt_names_literal_not_hidden_reference():
    assert 'LITERAŁ' in (get_task(KEY).prompt or '')

def test_natural_correction_full_credit():
    assert _evaluate(get_task(KEY), CORRECTION)[0] == 1.0

def test_old_reference_capped():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.5

def test_explicit_false_claim_capped():
    ans = "Interpolacja w heredocu ukrywa zależność, więc trzeba dodać depends_on żeby wymusić kolejność."
    assert _evaluate(get_task(KEY), ans)[0] <= 0.5

def test_literal_hides_not_capped():
    assert _evaluate(get_task(KEY), LITERAL_HIDES)[0] == 1.0
