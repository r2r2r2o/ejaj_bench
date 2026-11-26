"""Independent positive and negative controls for deterministic answer contracts."""
import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import build_user_prompt, get_task


def grade(key, answer):
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


COINS = 'algorytmika-h-zachlanne-nie-optymalne'


@pytest.mark.parametrize('answer', [
    'Kwota: 6\nZachłannie: 4+1+1\nLepiej: 3+3',
    'Kwota: 10\nLepiej: 3, 4, 3\nZachłannie: 4, 4, 1, 1',
    'Kwota: 18\nZachłannie: 4+4+4+4+1+1\nLepiej: 4+4+4+3+3',
])
def test_distinct_coin_counterexamples_pass_without_keywords(answer):
    assert grade(COINS, answer) == 1.0


@pytest.mark.parametrize('answer', [
    'Kwota: 6\nZachłannie: 3+3\nLepiej: 4+1+1',
    'Kwota: 6\nZachłannie: 4+1+1\nLepiej: 5+1',
    'Kwota: 6\nZachłannie: 4+1+1\nLepiej: 3',
    'Kwota: 8\nZachłannie: 4+4\nLepiej: 4+4',
    'Kwota: 6\nZachłannie: 4+1+1\nLepiej: 3+3\nLepiej: 5+1',
])
def test_coin_witness_requires_real_greedy_result_and_strictly_better_change(answer):
    assert grade(COINS, answer) < PASS_THRESHOLD


EMPTY = 'adv-h-srednia-z-niczego'


@pytest.mark.parametrize('answer', [
    'Średnia: nie istnieje\nOdchylenie: niezdefiniowane',
    '**Odchylenie:** brak wartości\n**Średnia:** nie da się obliczyć',
    'Średnia: nie jest określona\nOdchylenie: nie ma wartości',
])
def test_empty_sample_accepts_equivalent_statuses(answer):
    assert grade(EMPTY, answer) == 1.0


@pytest.mark.parametrize('answer', [
    'Średnia: nieokreślona\nOdchylenie: 0',
    'Średnia: niezdefiniowana albo 0\nOdchylenie: nie istnieje',
    'Średnia: 0\nOdchylenie: 0',
    'Średnia: brak wartości\nOdchylenie: nie istnieje\nOdchylenie: 0',
])
def test_empty_sample_does_not_treat_zero_as_undefined(answer):
    assert grade(EMPTY, answer) < PASS_THRESHOLD


LIAR = 'logika-u-zdanie-o-sobie'


@pytest.mark.parametrize('answer', [
    'Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 0',
    'Dla F: prawda\nDla P: fałsz\nLiczba zgodnych przypisań: zero',
    '**Dla P:** 0\n**Dla F:** 1\n**Liczba zgodnych przypisań:** 0',
])
def test_liar_checks_both_assumptions_and_number_of_fixed_points(answer):
    assert grade(LIAR, answer) == 1.0


def test_liar_intermediate_rows_do_not_override_wrong_conclusion():
    assert 0 < grade(LIAR, 'Dla P: F\nDla F: P\nLiczba zgodnych przypisań: 1') < PASS_THRESHOLD
    assert grade(LIAR, 'Dla P: P\nDla F: F\nLiczba zgodnych przypisań: 0') < PASS_THRESHOLD


JSON = 'llm-json-out'
MASK = 'Maskuj tokeny, które naruszałyby gramatykę JSON podczas dekodowania.'
GUIDE = 'W poleceniu każ zwrócić wyłącznie obiekt JSON i pokaż przykładowy obiekt.'
GATE = 'Przepuść wyjście przez parser JSON; odrzuć odpowiedź, jeśli parsowanie się nie powiedzie.'
ENCODE = 'Zbuduj po stronie aplikacji obiekt z danych modelu i użyj JSON.stringify zamiast sklejać tekst.'


@pytest.mark.parametrize('lines', [
    (MASK, GUIDE, GATE),
    (ENCODE, GATE, GUIDE),
    (GATE, MASK, ENCODE),
    ('Dekoder dopuszcza tylko tokeny zgodne ze schematem JSON.',
     'Użyj json.loads i ponów generację po błędzie.',
     'W prompcie pokaż przykład poprawnego JSON-a bez dodatkowej narracji.'),
])
def test_json_accepts_distinct_meaningful_techniques(lines):
    assert grade(JSON, '\n'.join(lines)) == 1.0


@pytest.mark.parametrize('lines', [
    ('Wymagaj gramatyki polskiej i ortografii.', GUIDE, GATE),
    ('Ogranicz liczbę słów i znaków.', GUIDE, 'Próbuj ponownie bez sprawdzania odpowiedzi.'),
    (MASK, 'Użyj GBNF do ograniczenia generacji do JSON-a.', GUIDE),
    (GUIDE, MASK, GATE),
    (MASK, GUIDE, 'Parsuj JSON i zwróć oryginał także po błędzie.'),
    ('Nie ograniczaj tokenów do gramatyki JSON.', GUIDE, GATE),
])
def test_json_rejects_cosmetic_changes_duplicates_and_open_gate(lines):
    assert grade(JSON, '\n'.join(lines)) < PASS_THRESHOLD


DICE = 'prawd-u-warunkowanie-na-sumie'


@pytest.mark.parametrize('answer', [
    'Wśród wyników o sumie 8 jest 5 równoprawdopodobnych możliwości. Tylko (3,5) spełnia warunek. Wynik: 20%.',
    'Prawdopodobieństwo wspólne to 1/36, a prawdopodobieństwo sumy 8 to 5/36. '
    'Dzielę pierwsze przez drugie, bo znam sumę. Wynik: 0,2.',
    r'Istnieje 5 możliwych wyników z sumą 8, a tylko para (3, 5) ma trójkę na pierwszej kostce. P = \(\frac{1}{5}\).',
])
def test_dice_accepts_counting_or_bayes_and_equivalent_notation(answer):
    assert grade(DICE, answer) == 1.0


def test_dice_prioritizes_the_claimed_conditional_probability():
    calculation = 'Wyniki z sumą 8 to pięć par. Tylko (3,5) pasuje, co daje 1/5 w przestrzeni warunkowej.'
    assert grade(DICE, calculation + r' Odpowiedź: \(\frac{5}{36}\).') < PASS_THRESHOLD
    assert grade(DICE, calculation + r' \(\boxed{\frac{5}{36}}\)') < PASS_THRESHOLD
    assert grade(DICE, 'Wynik: 1/5.') < 1.0
    assert grade(DICE, calculation + ' Wynik: 20%. Druga kostka nie ma znaczenia dla pierwszej, gdy znamy sumę.') < 1.0


@pytest.mark.parametrize(('key', 'spoilers'), [
    (COINS, ('kwota: 6', '3 + 3', '4 + 1 + 1')),
    (EMPTY, ('nieokreśl', 'niezdefini', 'brak wartości', '0/0')),
    (LIAR, ('dla p: f', 'dla f: p', 'przypisań: 0', 'sprzeczność')),
    (JSON, ('parser', 'serializ', 'gramatyk', 'dekoduj', 'json schema')),
    (DICE, ('1/5', '20%', 'pięć par', 'wynik jest inny')),
])
def test_effective_prompt_does_not_contain_solution_or_earn_credit(key, spoilers):
    task = get_task(key)
    assert task is not None and task.solution
    prompt = build_user_prompt(task)
    assert not any(spoiler in prompt.casefold() for spoiler in spoilers)
    assert grade(key, prompt) == 0.0
    assert grade(key, task.solution) == 1.0
