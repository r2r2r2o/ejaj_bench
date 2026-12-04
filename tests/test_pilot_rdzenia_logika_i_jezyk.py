"""Regresje poza zamrożonymi kartami, przez aktywny dispatcher oceny."""

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.reference import reference_solution


def _score(key, answer):
    task = get_task(key)
    assert task is not None
    if answer is None:
        answer = reference_solution(task)
    assert answer is not None
    score, detail = _evaluate(task, answer)
    return score, detail


@pytest.mark.parametrize('key', [
    'logika-sylogizm', 'log-negacja-zlozona', 'en-language-detection',
    'en-register', 'pl-homonimy', 'instr-json',
])
def test_active_reference_and_copied_prompt(key):
    task = get_task(key)
    assert task is not None
    assert _score(key, None)[0] == 1
    assert _score(key, build_user_prompt(task))[0] < PASS_THRESHOLD


@pytest.mark.parametrize('answer, expected', [
    ('**Tak** — każdy osobnik z zagrody jest ssakiem, a żaden ssak nie jest gadem.', 1),
    ('Tak. Żaden ssak nie należy do gadów, a wszystko w zagrodzie jest ssakiem.', 1),
    ('Tak: zwierzę będące gadem musiałoby w tej zagrodzie być zarazem ssakiem, '
     'co przeczy drugiej przesłance.', 1),
    ('Tak, bo zbiór zwierząt z zagrody jest podzbiorem ssaków, '
     'a zbiory ssaków i gadów są rozłączne.', 1),
    ('Tak', 0),
    ('Tak, bo wniosek jest prawdziwy.', 0),
    ('Tak. W zagrodzie są ssaki, więc nie ma w niej gadów.', 0),
    ('Tak. Każde zwierzę z zagrody jest ssakiem, a każdy gad jest ssakiem.', 0),
    ('Tak. Każde zwierzę w zagrodzie jest ssakiem, a żaden ssak nie jest gadem, '
     'chociaż niektóre zwierzęta w zagrodzie są gadami.', 0),
    ('Tak. Każdy osobnik z zagrody jest ssakiem, a żaden ssak nie jest gadem. '
     'Mimo to wniosek jest fałszywy.', 0),
    ('Nie. Każdy osobnik z zagrody jest ssakiem, a żaden ssak nie jest gadem.', 0),
])
def test_syllogism_requires_sound_justification(answer, expected):
    score, detail = _score('logika-sylogizm', answer)
    assert score == expected, detail


@pytest.mark.parametrize('answer, expected', [
    ('**Negacja:** Nie jest zimno lub nie pada deszcz.', 1),
    ('Negacja: deszcz nie pada ∨ nie ma chłodu.', 1),
    ('Negacja: Co najmniej jedno: nie pada lub nie jest zimno.', 1),
    ('Negacja: (brak deszczu) lub (nie jest zimno).', 1),
    ('Negacja: Nie jest zimno albo brak deszczu (możliwe oba naraz).', 1),
    ('Odpowiedź: Nie pada lub nie jest zimno.', 0),
    ('Negacja: Nie pada lub nie jest zimno — dokładnie jedno z dwojga.', 0),
    ('Negacja: Nie jest zimno lub nie pada, lecz nie oba warunki jednocześnie.', 0),
    ('Negacja: Nie jest zimno i nie pada, lub pada śnieg.', 0),
    ('Negacja: Nie pada lub nie jest zimno. Pada deszcz i jest zimno.', 0),
    ('Negacja: Nie pada lub jest zimno.', 0),
    ('Negacja: Nie pada lub nie jest zimno.\nNegacja: Nie pada i nie jest zimno.', 0),
])
def test_demorgan_binds_label_operands_and_operator(answer, expected):
    score, detail = _score('log-negacja-zlozona', answer)
    assert score == expected, detail


@pytest.mark.parametrize('answer, expected', [
    ('Use fewer with count nouns (fewer bicycles) and less with mass nouns (less flour).', 1),
    ('For things that can be counted, use fewer (fewer coins); for amounts measured as '
     'a whole, use less (less rice).', 1),
    ('Less goes with quantities you measure (less fresh air), whereas fewer applies '
     'to things you can count (fewer empty boxes).', 1),
    ('Fewer is for discrete items, e.g. fewer buses; less is for amounts, e.g. less oil.', 1),
    ('Use fewer with countable nouns (fewer apples) and less with uncountable nouns '
     '(less milk), but that distinction is wrong.', 0),
    ('Fewer is not for countable nouns (fewer tickets) and less is for mass nouns (less dust).', 0),
    ('Fewer is for count nouns, e.g. fewer sand; less is for mass nouns, e.g. less chairs.', 0),
    ('Fewer is for count nouns (fewer chairs) and less is for mass nouns (less water), '
     'or fewer furniture and less bicycles.', 0),
    ('Fewer is for count nouns and less is for mass nouns (fewer chairs and less water, '
     'but those examples are wrong).', 0),
    ('Use fewer with count nouns (fewer chairs) and less with mass nouns (less water); '
     'that rule is not reversed.', 1),
    ('Fewer apples and less milk.', 0),
])
def test_countability_binds_rule_and_examples(answer, expected):
    score, detail = _score('en-language-detection', answer)
    assert score == expected, detail


@pytest.mark.parametrize('answer, expected', [
    ('Dear Release Team, the build has failed again, preventing us from continuing. '
     'Please give its repair top priority.', True),
    ('Dear Colleagues, the build keeps failing and our work cannot proceed. '
     'Would you arrange an immediate repair?', True),
    ('Dear Team, could you urgently resolve the build failure? The problem is not fixed, '
     'and we remain blocked.', True),
    ('Dear Support, the build failed and we are blocked; please prioritize a fix. '
     'Actually, it now succeeds.', False),
    ('Dear Team, the build is failing and our work is blocked. Please address this promptly. '
     'No intervention is required.', False),
    ('Dear Team, the build failed and is blocking your team. We will fix it quickly.', False),
    ('Dear Team, please fix the build promptly. The email delivery failed and we are blocked.', False),
    ('Dear Team, please fix the failing build promptly. We can now proceed as normal.', False),
    ('Dear Team, the build failed and we are blocked. Please do not fix it promptly.', False),
    ('Dear Team, our build failed and we are blocked. Could you give this top priority '
     'and restore the build?', True),
    ('Dear Team, the build failed and we are blocked. We will request an urgent repair ourselves.', False),
])
def test_email_keeps_roles_urgency_and_current_failure(answer, expected):
    score, detail = _score('en-register', answer)
    assert (score >= PASS_THRESHOLD) is expected, detail
    if expected:
        assert score == 1, detail


@pytest.mark.parametrize('answer, expected', [
    ('- Zamek do drzwi w warowni\n- Twierdza\n- Zamek błyskawiczny', 1),
    ('1. Warowna siedziba\n2. Mechanizm ryglujący komorę nabojową\n3. Zapięcie z suwakiem', 1),
    ('Budowla obronna.\nUrządzenie do zamykania drzwi.\nMechanizm pistoletu zamykający komorę.', 1),
    ('To nie forteca.\nNie suwak.\nNie mechanizm do drzwi.', 0),
    ('Suwak to twierdza.\nForteca to zamek błyskawiczny.\nDrzwi oznaczają warownię.', 0),
    ('Forteca.\nSuwak.\nNie jest mechanizmem do zamykania drzwi.', 0.5),
    ('Warownia.\nZamek do drzwi.\nZapięcie błyskawiczne, ale nie jest to znaczenie wyrazu.', 0.5),
    ('Forteca, suwak, zamek w drzwiach.', 0),
    ('Warownia.\nTwierdza.\nMechanizm zamykania drzwi.', 0.5),
    ('Forteca.\nSuwak.\nZamek do drzwi.\nZamek karabinu.', 0),
    ('Budynek gospodarczy.\nKurtka.\nPistolet.', 0),
    ('Twierdza\nDrzwi\nSuwak', 0.5),
    ('Twierdza\nZamek drzwi otwierany kluczem\nSuwak', 1),
])
def test_lock_requires_three_distinct_meanings_in_three_lines(answer, expected):
    score, detail = _score('pl-homonimy', answer)
    assert score == expected, detail


def test_json_swapped_values_do_not_earn_schema_credit():
    score, detail = _score('instr-json', '{"pierwiastek":"Fe","symbol":"żelazo"}')
    assert score == 0.0, detail
