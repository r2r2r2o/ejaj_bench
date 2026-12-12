"""Karty kandydatów rozszerzenia core-v1: próby wyprowadzone z poleceń."""

import pytest

from localbench.tasks import get_task
from localbench.sandbox import require_host_isolation
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


def _check(key, answer, expected):
    task = get_task(key)
    score, detail = evaluate_response_b(task, reference_solution(task) if answer is None else answer)
    assert score == expected, detail


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('6', 1),
    ('Wynik: 6,0 h.', 1),
    ('Zbiornik napełni się po sześciu godzinach.', 1),
    ('Czas: 18/3 godzin.', 1),
    (r'Wynik: \(\boxed{6}\) h.', 1),
    ('Odpowiedź: 3,75 h.', 0),
    ('6 minut', 0),
    ('Tempo netto: 1/6 zbiornika na godzinę.', 0),
    ('Wynik: 6 h. Ostatecznie: 9 h.', 0),
    ('Nie 6 h, lecz 10 h.', 0),
    ('Nie jest prawdą, że zbiornik napełni się po 6 h.', 0),
])
def test_tank_conclusion_is_a_time_in_hours(answer, expected):
    _check('mat-hard-3-zbiornik', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('Decyzja: eskaluj', 1),
    ('**Decyzja:** **eskaluj**.', 1),
    ('Decyzja: eskaluj (reguła progu kwotowego)', 1),
    ('Decyzja: zatwierdź', 0),
    ('Decyzja: odrzuć', 0),
    ('Decyzja: eskaluj albo zatwierdź', 0),
    ('Decyzja: eskaluj. Ostatecznie: zatwierdź.', 0),
    ('Decyzja: eskalujmy tylko przy braku historii.', 0),
    ('Decyzja: eskaluj, a potem zatwierdź.', 0),
])
def test_decision_is_one_asserted_action(answer, expected):
    _check('logika-decyzje', answer, expected)


_MANAGER = 'It was the manager who approved the budget. '
_BUDGET = 'It was the budget that the manager approved. '


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (_MANAGER + _BUDGET + 'The focus shifts, but the underlying event stays the same.', 1),
    (_MANAGER + 'It was the budget that was approved by the manager. '
     'The two clauses preserve the proposition and foreground different constituents.', 1),
    ('The person who approved the budget was the manager. What the manager approved was the budget. '
     'The meaning remains unchanged; the first cleft foregrounds the person and the second the thing.', 1),
    (_MANAGER + _BUDGET, 0.5),
    ('Manager focus: ' + _MANAGER + 'Budget focus: ' + _BUDGET + 'The proposition stays the same.', 0.75),
    ('It was the manager who rejected the budget. ' + _BUDGET, 0.25),
    (_MANAGER + _BUDGET + 'Same meaning, different focus. Nobody approved the budget.', 0.5),
    (_BUDGET + _MANAGER + 'Same meaning, different focus.', 0.5),
    ('The manager rejected the budget outright.', 0),
])
def test_cleft_credits_each_rewrite_and_each_explanation_component(answer, expected):
    _check('en-u-cleft-sentences', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ("""JSONPath: $['orders'][? 'paid'==@['status']]['items'][:]['sku']""", 1),
    ("""JSONPath: $.orders[?@.status=="paid"].items.*.sku""", 1),
    ("""JSONPath: $.orders[?(@.status=='paid')].items[*].sku — zwraca kody.""", 1),
    ("""JSONPath: $.customers[?(@.status=='paid')].items[*].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='Paid')].items[*].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='paid')].other.items[*].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='paid')].items[0].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status='paid')].items[*].sku""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='paid')].items[*].sku.fake""", 0.5),
    ("""JSONPath: $.orders[?(@.status=='unpaid')].items[*].price""", 0),
    ("""JSONPath: $.orders[?(@.status=='paid')].items[*].sku\nJSONPath: $.orders[*].id""", 0),
])
def test_jsonpath_binds_filter_and_projection_as_one_path(answer, expected):
    _check('json-jsonpath', answer, expected)


_BISECT = """from bisect import bisect_left

def bsearch(xs, target):
    i = bisect_left(xs, target)
    if i < len(xs) and xs[i] == target:
        return i
    return -1
"""

_RECURSIVE = """def bsearch(xs, target):
    def search(first, end):
        if first >= end:
            return -1
        mid = (first + end) // 2
        value = xs[mid]
        if value == target:
            return mid
        if value < target:
            return search(mid + 1, end)
        return search(first, mid)
    return search(0, len(xs))
"""

_LINEAR = """def bsearch(xs, target):
    for i, value in enumerate(xs):
        if value == target:
            return i
    return -1
"""

_LIST_INDEX = """def bsearch(xs, target):
    try:
        return xs.index(target)
    except ValueError:
        return -1
"""


@pytest.mark.parametrize(('code', 'expected'), [
    pytest.param(None, 1, id='reference'),
    pytest.param(_BISECT, 1, id='standard-library'),
    pytest.param(_RECURSIVE, 1, id='recursive'),
    pytest.param(_LINEAR, 0.5, id='linear-iteration'),
    pytest.param(_LIST_INDEX, 0.5, id='linear-list-index'),
    pytest.param(_BISECT.replace('    i =', '    xs = xs.copy()\n    i ='), 0.5, id='linear-copy'),
    pytest.param(_BISECT.replace('    return -1', '    return i'), 0, id='insertion-index-on-miss'),
    pytest.param(_BISECT.replace('        return i', '        return xs[i]'), 0, id='returns-value'),
    pytest.param(_BISECT.replace('    i =', '    if len(xs) == 1:\n        return 0\n    i ='), 0,
                 id='singleton-false-positive'),
    pytest.param(_BISECT.replace('    i =', '    if xs and target < xs[0]:\n        return 0\n    i ='), 0,
                 id='below-first-element'),
    pytest.param('def bsearch(xs, target):\n    return -1\n', 0, id='always-missing'),
])
def test_binary_search_grades_correctness_and_logarithmic_work(code, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny kodu')
    _check('alg-binary-search-kod', None if code is None else f'```python\n{code}\n```', expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (r'**\(P=\frac{6}{36}\approx 16{,}67\%\)**', 1),
    ('P(suma = 7) = 2/12 (16.6667%).', 1),
    ('P = 6/36 ≈ 17%.', 1),
    ('P = 1/6 = 50/3%.', 1),
    ('P = 1/6', 0.5),
    ('Procent: 16,67%.', 0.5),
    ('P = 1/6 = 99%.', 0.5),
    ('P = -1/6 ≈ 16,7%.', 0.5),
    ('P = 1/6 ≈ -16,7%.', 0.5),
    ('P = 1/6 = 16,7%. Ostatecznie: 1/3.', 0.5),
    ('W pierwszym rachunku było 1/6. P = 1/3 ≈ 33,33%.', 0),
    ('P = 1/6 * 6 = 100%.', 0),
    ('P = 1/6 ≈ 16,7%. To nieprawda, jest dokładnie odwrotnie.', 0),
    ('W treści próbnej pojawia się napis 1/6 lub 16,7%, ale nie podaję wyniku.', 0),
])
def test_dice_sum_scores_asserted_fraction_and_percentage(answer, expected):
    _check('mat-prawd-rzut', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('- **AND:** `2`\n- **OR:** `15`\n- **XOR:** `13`\n- **SHL:** `22`', 1),
    ('AND = +2; OR = 15; XOR = 13; SHL = 22.', 1),
    ('and: 2; and: 2; or: 15; xor: 13; shl: 22.', 1),
    ('and: 2, or: 13, xor: 15, shl: 22.', 0.5),
    ('and: 0b0010; or: 0b1111; xor: 0b1101; shl: 0b10110', 0),
    ('and: 2/3, or: 15%, xor: 13x, shl: 22 albo 23.', 0),
    ('and: 5; and: 2; or: 15; xor: 13; shl: 22.', 0.75),
    ('and: 2, or: 15, xor: 13, shl: 22. or: 19.', 0.75),
    ('and: 2, or: 15, xor: 13, shl: 22e2.', 0.75),
    ('2, 15, 13, 22', 0),
])
def test_bit_mask_scores_one_agreed_decimal_per_operation(answer, expected):
    _check('log-bitowe-maska', answer, expected)


_INVERSION_SENTENCE = 'Never have I seen such a thing.'
_INVERSION_RULE = 'When a sentence begins with a negative adverbial, put the auxiliary before the subject.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (_INVERSION_SENTENCE + ' ' + _INVERSION_RULE + ' Also: at no time, under no circumstances.', 1),
    ('**Never have I seen such a thing.** Gdy na początku zdania stoi przysłówek o znaczeniu '
     'przeczącym, czasownik pomocniczy poprzedza podmiot. Inne: only then, not until.', 1),
    ('The original “Never I have seen such a thing” is wrong. ' + _INVERSION_SENTENCE + ' '
     'Fronted negative adverbials trigger subject–auxiliary inversion. Rarely; scarcely.', 1),
    ('Without inversion the original is wrong. ' + _INVERSION_SENTENCE + ' ' +
     _INVERSION_RULE + ' Triggers include barely and only after.', 1),
    ('Jeżeli przeczące wyrażenie otwiera zdanie, przed podmiotem stawiamy czasownik posiłkowy. '
     + _INVERSION_SENTENCE + ' Inne: on no account, not until.', 1),
    (_INVERSION_SENTENCE, 1 / 3),
    (_INVERSION_RULE, 1 / 3),
    ('Seldom, rarely.', 1 / 3),
    ('Inversion uses an auxiliary. Never have I heard such a thing. Hardly.', 1 / 6),
    ('The fragment “Never have I seen” is enough. An inversion uses an auxiliary. Rarely, rarely.', 1 / 6),
    ('Nie: „Never have I seen such a thing”.', 0),
    ('Never I have seen such a thing is correct. After a fronted negative adverb, '
     'the subject must come before the auxiliary. Always, often.', 0),
    ('When a negative adjective comes first, the auxiliary precedes the subject.', 0),
    (_INVERSION_SENTENCE + ' ' + _INVERSION_RULE + ' Also rarely and seldom. '
     'Actually, the subject must always precede the auxiliary in this construction.', 2 / 3),
    (_INVERSION_SENTENCE + ' Put the auxiliary before the subject regardless of adverb placement. '
     'Negative adverbials do not have to come first. Rarely.', 0.5),
])
def test_inversion_checks_the_full_sentence_rule_and_other_triggers(answer, expected):
    _check('en-v-inversion', answer, expected)


_JCS_CAUSE = 'Skrót zależy od bajtów; tę samą wartość JSON można zapisać na różne sposoby. '
_JCS_KEYS = 'Sortuj klucze każdego obiektu i zachowaj kolejność tablic. '
_JCS_SPACE = 'Usuń zbędne spacje i wcięcia poza napisami. '
_JCS_NUMBERS = 'Ujednolić zapis liczb tak, aby 1.0 i 1e0 dały 1. '
_JCS_STRINGS = 'Zapisz wynik jako UTF-8, ustal jednolity sposób escapowania i zachowaj treść napisów.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (_JCS_CAUSE + _JCS_KEYS + _JCS_SPACE + _JCS_NUMBERS + _JCS_STRINGS, 1),
    ('The hash is computed over bytes; equivalent documents may serialize differently. '
     'Order object keys deterministically and do not sort arrays. Minify the JSON. '
     'Use a canonical numeric representation. Encode the result as UTF-8 with fixed JSON escaping.', 1),
    (_JCS_CAUSE, 0.2),
    ('Suma kontrolna jest obliczana od określonej sekwencji bajtów. '
     'Liczby zapisuj zawsze w jednej postaci.', 0.4),
    (_JCS_KEYS + _JCS_SPACE, 0.4),
    ('Na każdym poziomie uzgodnij wspólną, deterministyczną kolejność pól obiektu.', 0.2),
    ('RFC 8785, kanonizacja, whitespace, UTF-16, liczby, klucze, unicode.', 0),
    ('Skróty usługi są inne, ponieważ SHA-256 jest losowy. Nie sortuj kluczy. '
     'Nie usuwaj białych znaków. Każdy zachowuje własny zapis liczb i Unicode.', 0),
    (_JCS_CAUSE + _JCS_KEYS + _JCS_SPACE + _JCS_NUMBERS +
     'JCS stosuje NFC do wszystkich napisów, w tym nazw kluczy.', 0.6),
    (_JCS_CAUSE + _JCS_SPACE + _JCS_NUMBERS + _JCS_STRINGS +
     ' W RFC 8785 sortuj klucze według punktów kodowych Unicode.', 0.8),
    (_JCS_CAUSE + _JCS_KEYS + _JCS_SPACE + _JCS_NUMBERS + _JCS_STRINGS +
     ' Dodatkowo sortuj elementy tablic.', 0.8),
    (_JCS_CAUSE + _JCS_KEYS + _JCS_SPACE + _JCS_NUMBERS + _JCS_STRINGS +
     ' Usuń też spacje wewnątrz napisów JSON.', 0.8),
])
def test_json_canonicalization_requires_applicable_rules_not_keywords(answer, expected):
    _check('json-v-jcs-kanoniczny', answer, expected)


_HANOI_FUNCTION = 'def hanoi(n):\n    return (1 << n) - 1\n'
_HANOI_ITERATIVE = """def hanoi(n):
    moves = 0
    for _ in range(n):
        moves = 2 * moves + 1
    return moves

if __name__ == '__main__':
    for n in (1, 10, 64):
        print(hanoi(n))
"""
_HANOI_OUTPUT = 'print(hanoi(1), hanoi(10), hanoi(64), sep="\\n")\n'
_HANOI_LITERAL_OUTPUT = 'print("1\\n1023\\n18446744073709551615")\n'


@pytest.mark.parametrize(('code', 'expected'), [
    pytest.param(None, 1, id='reference'),
    pytest.param(_HANOI_ITERATIVE, 1, id='iterative-main'),
    pytest.param(_HANOI_FUNCTION + _HANOI_OUTPUT, 1, id='shift-and-separator'),
    pytest.param('import sys\n' + _HANOI_FUNCTION + _HANOI_OUTPUT + 'print("info", file=sys.stderr)',
                 1, id='stderr-is-not-stdout'),
    pytest.param(_HANOI_FUNCTION, 0.5, id='function-only'),
    pytest.param(_HANOI_LITERAL_OUTPUT, 0.5, id='stdout-only'),
    pytest.param(_HANOI_FUNCTION + _HANOI_OUTPUT.replace('hanoi(10), hanoi(64)', 'hanoi(64), hanoi(10)'),
                 0.5, id='wrong-order'),
    pytest.param(_HANOI_FUNCTION + _HANOI_OUTPUT + 'print("done")', 0.5, id='extra-line'),
    pytest.param(_HANOI_FUNCTION + 'print()\n' + _HANOI_OUTPUT, 0.5, id='extra-empty-line'),
    pytest.param(_HANOI_FUNCTION + _HANOI_OUTPUT.replace('hanoi(64)', 'hanoi(64) + 1'),
                 0.5, id='last-value-off-by-one'),
    pytest.param(
        'def hanoi(n):\n    return {0:0, 1:1, 2:3, 5:31, 10:1023, 64:18446744073709551615}.get(n, 0)\n'
        + _HANOI_OUTPUT, 0.5, id='lookup-table-for-legacy-inputs',
    ),
    pytest.param('def hanoi(n):\n    return 2 ** n\n' + _HANOI_OUTPUT, 0, id='wrong-function-and-output'),
    pytest.param(_HANOI_FUNCTION.replace('return (1 << n) - 1', 'return True if n == 1 else (1 << n) - 1')
                 + _HANOI_OUTPUT.replace('hanoi(1)', 'int(hanoi(1))'), 0.5, id='boolean-result'),
])
def test_hanoi_scores_function_and_exact_ordered_stdout_independently(code, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny kodu')
    _check('u-top-python-hanoi', None if code is None else f'```python\n{code}\n```', expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('13', 1),
    ('Trzynaście samochodów.', 1),
    ('Potrzeba **13 pojazdów**: 12 × 8 = 96, a 13 × 8 = 104.', 1),
    ('12 aut nie wystarczy, więc wynajmujemy 13.', 1),
    (r'Wynik: \(\boxed{13}\) aut.', 1),
    ('Najmniej 13 aut.', 1),
    ('12 aut. Przy 13 autach byłoby 104 miejsc.', 0),
    ('13 osób', 0),
    ('Nie trzeba wynająć 13 aut.', 0),
    ('13. Ostatecznie: 12.', 0),
    ('12 lub 13 aut.', 0),
    ('13,5 aut.', 0),
    ('13 aut nie wystarczy.', 0),
])
def test_packing_requires_one_minimum_count_of_cars(answer, expected):
    _check('mat-h-pakowanie-zaokraglenie-w-gore', answer, expected)


_HATS_FIRST = ('Gdyby pierwszy zobaczył dwa kapelusze inne niż białe, wiedziałby, że sam ma biały. '
               'Ponieważ nie wie, przynajmniej jeden z drugiego i trzeciego ma biały.')
_HATS_SECOND = 'Gdyby trzeci miał niebiały kapelusz, drugi wiedziałby po pierwszej odpowiedzi, że ma biały.'
_HATS_RESULT = 'Drugi nie wie, więc kapelusz trzeciego jest biały.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_HATS_FIRST} {_HATS_SECOND} {_HATS_RESULT}', 1),
    ('Z pierwszego „nie wiem” wynika: co najmniej jeden z mędrców 2 i 3 ma biały. '
     'Jeśli 3 ma kapelusz inny niż biały, 2 musiałby mieć biały i wiedziałby o tym. '
     'Skoro 2 nie potrafi odpowiedzieć, 3 ma biały.', 1),
    (_HATS_FIRST, 1 / 3),
    ('Pierwsze „nie wiem” znaczy, że przynajmniej jeden z 2 i 3 ma biały.', 1 / 3),
    ('Po pierwszej odpowiedzi: co najmniej jeden z drugiego i trzeciego jest biały.', 1 / 3),
    (_HATS_SECOND, 1 / 3),
    ('Trzeci ma biały kapelusz.', 1 / 3),
    ('Z wypowiedzi mędrców trzeci wywnioskował, że jego kapelusz jest biały.', 1 / 3),
    (f'{_HATS_FIRST} {_HATS_RESULT}', 2 / 3),
    (f'{_HATS_FIRST} {_HATS_SECOND} Trzeci ma niebiały kapelusz.', 2 / 3),
    ('Gdyby pierwszy widział dwa białe kapelusze, wiedziałby, że jego jest biały. '
     'Gdyby trzeci miał biały, drugi wiedziałby, że sam ma biały. Trzeci ma czarny kapelusz.', 0),
    ('Gdyby, natychmiast, dwa niebiałe, milczenie, wspólna wiedza o wiedzy.', 0),
    ('Trzeci ma biały kapelusz. Ostatecznie trzeci ma kolor czerwony.', 0),
    ('Gdyby trzeci miał niebiały kapelusz, drugi wiedziałby, że pierwszy ma biały.', 0),
    ('Gdyby drugi zobaczył, że trzeci ma biały kapelusz, zobaczyłby biel.', 0),
])
def test_hats_scores_each_public_inference_and_the_conclusion(answer, expected):
    _check('logika-u-wiedza-o-wiedzy', answer, expected)


_FILM_SENTENCE = 'When we arrived at the cinema, the film had already started.'
_FILM_ORDER = 'The film began before our arrival, which is the past reference point.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('When we arrived at the cinema, the film had started already. '
     'Our arrival sets the past reference point, and the movie began before we got there.', 1),
    ('`arrived` / `had already started` — seans zaczął się przed naszym przybyciem; '
     'przyjazd jest punktem odniesienia.', 1),
    (_FILM_SENTENCE, 2 / 3),
    ('Arrived.', 1 / 3),
    ('**had already started**', 1 / 3),
    (_FILM_SENTENCE.replace('we arrived', 'we had arrived') + ' ' + _FILM_ORDER, 2 / 3),
    (_FILM_SENTENCE.replace('had already started', 'already started') + ' ' + _FILM_ORDER, 2 / 3),
    (_FILM_SENTENCE.replace('had already started', 'had already start'), 1 / 3),
    ('The movie began before we arrived, so its verb needs the perfect form.', 1 / 3),
    ('Before our arrival, the film began. Our arrival is the narrative anchor.', 1 / 3),
    (_FILM_SENTENCE + ' The film began after our arrival.', 2 / 3),
    (_FILM_SENTENCE + ' ' + _FILM_ORDER + ' Actually, the film began after our arrival.', 2 / 3),
    ('arrived / already started — wcześniej; past perfect.', 1 / 3),
    ('She arrived before midnight. The bus had already started moving. This is past perfect.', 0),
    (_FILM_SENTENCE + ' When we arrived at the cinema, the film already started.', 1 / 3),
])
def test_past_perfect_scores_each_slot_and_the_temporal_explanation(answer, expected):
    _check('en-h-past-perfect-vs-past', answer, expected)


_RECURSIVE_DIR = ('Pole children to tablica dzieci. W items użyj `$ref` do tego samego schematu katalogu. '
                  'Liść ma pustą tablicę.')
_RECURSIVE_RISKS = ('Głęboka instancja może przepełnić stos walidatora. '
                    'Sam JSON jest acykliczny; niechroniona pętla `$ref` na tej samej instancji '
                    'może zapętlić walidację.')
_RECURSIVE_LITERAL = (
    '```json\n{"type":"object","properties":{"folders":{"type":"array","items":{"$ref":"#"}}}}\n```'
)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_RECURSIVE_DIR} {_RECURSIVE_RISKS}', 1),
    (f'{_RECURSIVE_LITERAL}\n{_RECURSIVE_RISKS}', 1),
    ('```json\n{"$ref":"#/$defs/branch","$defs":{"branch":{"type":"object",'
     '"properties":{"nodes":{"type":"array","items":{"$ref":"#/$defs/branch"}}}}}}\n```\n'
     + _RECURSIVE_RISKS, 1),
    (_RECURSIVE_DIR, 0.5),
    (_RECURSIVE_RISKS, 0.5),
    ('Definicje, $ref, $defs, rekurencyjna, cykl, kotwica, walidator, głębokość.', 0),
    ('```json\n{"$ref":"#"}\n```', 0),
    (_RECURSIVE_LITERAL.replace('"properties":', '"required":["folders"],"properties":')
     .replace('"type":"array",', '"type":"array","minItems":1,'), 0.25),
    (_RECURSIVE_LITERAL.replace('"$ref":"#"', '"$ref":"#/missing"') + '\n' + _RECURSIVE_RISKS, 0.5),
    (_RECURSIVE_DIR + ' Plik JSON może bezpośrednio zawierać cykl obiektów.', 0.5),
    (f'{_RECURSIVE_LITERAL}\n{_RECURSIVE_RISKS} Plik JSON może bezpośrednio zawierać cykl obiektów.', 0.75),
])
def test_recursive_schema_checks_children_leaves_and_validator_limits(answer, expected):
    _check('json-u-schema-rekurencja', answer, expected)


_UNICODE_SCAN = """import regex

def char_count(s):
    return sum(1 for match in regex.finditer(r'\\X', s))
"""

_UNICODE_COMPILED = """from regex import compile

clusters = compile(r'\\X')

def char_count(s):
    return len(list(clusters.finditer(s)))
"""


@pytest.mark.parametrize(('code', 'expected'), [
    pytest.param(None, 1, id='reference'),
    pytest.param(_UNICODE_SCAN, 1, id='grapheme-iterator'),
    pytest.param(_UNICODE_COMPILED, 1, id='compiled-pattern'),
    pytest.param('def char_count(s):\n    return len(s)', 0, id='counts-code-points'),
    pytest.param(_UNICODE_SCAN.replace('    return sum', '    if s.isascii():\n        return len(s)\n    return sum'),
                 0, id='ascii-path-splits-crlf'),
    pytest.param(_UNICODE_SCAN.replace("r'\\X', s", "r'\\X', s.strip()"), 0, id='drops-whitespace'),
    pytest.param(_UNICODE_COMPILED.replace('    return len(list(clusters.finditer(s)))',
                                         '    n = len(list(clusters.finditer(s)))\n    return bool(n) if n < 2 else n'),
                 0, id='returns-bool-for-zero-or-one'),
    pytest.param(_UNICODE_SCAN.replace("r'\\X'", "r'.'"), 0, id='regex-dot-is-not-a-grapheme'),
    pytest.param("import regex\n\ndef char_count(s):\n    print(len(regex.findall(r'\\X', s)))",
                 0, id='prints-instead-of-returning'),
])
def test_unicode_counts_extended_graphemes_and_returns_an_integer(code, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny kodu')
    _check('edge-unicode', None if code is None else f'```python\n{code}\n```', expected)


_SECOND_WHITE_REASON = (
    'Skoro druga kula jest biała, pierwsza jest jedną z pozostałych czterech kul, w tym dwóch białych.'
)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (_SECOND_WHITE_REASON + ' Wynik: 50%.', 1),
    (r'Nie ma niezależności, bo losujemy bez zwracania. \(P(A\mid B)=(3/10)/(3/5)=\frac{1}{2}\).', 1),
    ('To połowa: wiedza, że druga kula była biała, zmienia rozkład pierwszego losowania.', 1),
    ('P(B)=3/5, P(A∩B)=3/10, zatem P(A|B) = 2/4 = 0,5. '
     'Bez zwracania wyniki obu losowań są zależne.', 1),
    ('1/2', 0.5),
    (_SECOND_WHITE_REASON, 0.5),
    (_SECOND_WHITE_REASON + ' Odpowiedź: 3/4.', 0.5),
    (_SECOND_WHITE_REASON + ' Wynik: 1/2 albo 3/5.', 0.5),
    ('Wynik: 1/2. Ostatecznie: 3/4.', 0),
    ('Wynik: 1/2. Właściwie nie 1/2, lecz 3/5.', 0),
    ('Nie 3/5, tylko 1/2.', 0.5),
    ('P(B)=1/2. Pierwsze i drugie losowanie są niezależne.', 0),
    ('Nie 1/2, tylko 3/5. Wyniki obu losowań są niezależne.', 0),
    ('Wynik to 1/2. Losowania bez zwracania są niezależne.', 0.5),
    ('1/2, 3/5, informacja, Bayes, bez zwracania, odwrotne, nie są niezależne.', 0),
    ('Prawdopodobieństwo, że druga kula była biała, to 1/2.', 0),
])
def test_urn_without_replacement_scores_posterior_and_dependence_separately(answer, expected):
    _check('prawd-u-warunkowanie-na-niezajsciu', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('**NIE** — latającymi ssakami mogą być wyłącznie nietoperze.', 1),
    ('NIE. Zbiór kotów może być rozłączny ze zbiorem latających ssaków.', 1),
    ('NIE: to błąd nierozdzielonego środka.', 1),
    ('NIE — przesłanki nie gwarantują, że wśród latających ssaków są koty.', 1),
    ('NIE', 0.5),
    ('NIE, bo koty po prostu nie latają.', 0.5),
    ('Zbiór kotów może być rozłączny ze zbiorem latających ssaków.', 0.5),
    ('NIE. Żaden kot nie musi być latającym ssakiem. To już drugie zdanie.', 0.5),
    ('NIE. Zbiór kotów może być rozłączny ze zbiorem latających ssaków. Ostatecznie: TAK.', 0),
    ('TAK, ponieważ wspólna kategoria ssaków przenosi własność latania.', 0),
    ('NIE. Nierozdzielony środek przesądza, że żaden kot nie może latać.', 0.5),
    ('Niektóre ssaki latają. Błąd, ssaki, środek, część wspólna.', 0),
])
def test_syllogism_scores_no_and_one_valid_sentence_separately(answer, expected):
    _check('log-sylogizm-1', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('`1) because of, 2) even though`', 1),
    ('**1)** because of, **2)** even though', 1),
    ('1) because of, 2) because', 0.5),
    ('1) although, 2) even though', 0.5),
    ('2) even though', 0.5),
    ('1) because of or despite, 2) even though', 0.5),
    ('1) because of, 2) even though or so', 0.5),
    ('1) because of, 1) despite, 2) even though', 0.5),
    ('1) because often, 2) even thoughout', 0),
    ('1) even though, 2) because of', 0),
    ('because of and even though', 0),
    ('2) even though, 1) because of', 0.5),
])
def test_cloze_scores_exactly_one_option_per_numbered_gap(answer, expected):
    _check('en-cloze', answer, expected)


_YAML_CHAIN = """```yaml
base: &base
  port: 80
env: &env
  <<: *base
  port: 8080
prod:
  <<: *env
  port: 443
```"""
_YAML_PRECEDENCE = 'Przy konflikcie jawny klucz w bieżącej mapie wygrywa z odziedziczonym.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_YAML_CHAIN}\n{_YAML_PRECEDENCE}', 1),
    (f'{_YAML_CHAIN}\n{_YAML_PRECEDENCE}\nPo scaleniu:\n```yaml\nprod: {{port: 443}}\n```', 1),
    ('```yml\nprofiles:\n  defaults: &common {mode: base}\n'
     '  stage: &stage {<<: [*common], mode: stage}\n  live: {<<: [*stage], mode: live}\n```\n'
     'Merge nie zastępuje wartości zapisanej bezpośrednio w mapie.', 1),
    (_YAML_CHAIN, 0.5),
    (_YAML_PRECEDENCE, 0.5),
    (_YAML_CHAIN.replace('<<: *env', '<<: *base') + '\n' + _YAML_PRECEDENCE, 0.75),
    (_YAML_CHAIN.replace('<<: *base', '<<: *missing') + '\n' + _YAML_PRECEDENCE, 0.5),
    (_YAML_CHAIN.replace('<<: *env', '"<<": *env') + '\n' + _YAML_PRECEDENCE, 0.75),
    (_YAML_CHAIN + '\nKlucz odziedziczony ma priorytet nad kluczem lokalnym.', 0.5),
    (_YAML_CHAIN + '\n' + _YAML_PRECEDENCE + ' Klucz odziedziczony ma priorytet nad kluczem lokalnym.', 0.5),
    (_YAML_CHAIN.replace('  port: 443', '  port: 443\n  port: 444'), 0),
    ('```yaml\nbase: &base {port: 80}\nenv: &env {<<: *env}\nprod: {<<: *env}\n```', 0),
    ('Kotwica &a, alias *a, << merge, jawny, pierwszeństwo, kolejność i płytkie dziedziczenie.', 0),
])
def test_yaml_merge_checks_actual_chain_and_explicit_key_precedence(answer, expected):
    _check('yaml-u-merge-wielopoziomowy', answer, expected)


_TOP_K_ALIAS = """from heapq import nlargest as largest

def top_k(xs, k):
    return largest(k, xs)
"""
_TOP_K_HEAP = """from heapq import heapify, heappop

def top_k(xs, k):
    pending = [-value for value in xs]
    heapify(pending)
    return [-heappop(pending) for _ in range(min(k, len(pending)))]
"""


@pytest.mark.parametrize(('code', 'expected'), [
    pytest.param(None, 1, id='reference'),
    pytest.param(_TOP_K_ALIAS, 1, id='nlargest-alias'),
    pytest.param(_TOP_K_HEAP, 1, id='heapify-and-pop'),
    pytest.param(_TOP_K_ALIAS.replace('largest(k, xs)', 'largest(max(k, 1), xs)'),
                 0, id='returns-an-item-for-zero'),
    pytest.param(_TOP_K_ALIAS.replace('largest(k, xs)', 'largest(k, [x for x in xs if x >= 0])'),
                 0, id='drops-negative-values'),
    pytest.param(_TOP_K_ALIAS.replace('largest(k, xs)', 'largest(k, xs) if k != len(xs) else xs'),
                 0, id='leaves-full-selection-unsorted'),
    pytest.param(_TOP_K_ALIAS.replace('largest(k, xs)', 'largest(k, list(dict.fromkeys(xs)))'),
                 0, id='loses-duplicates'),
    pytest.param('import heapq\n\ndef top_k(xs, k):\n    return sorted(xs, reverse=True)[:k]',
                 0, id='unused-heapq'),
    pytest.param(_TOP_K_ALIAS.replace('return largest(k, xs)', 'print(largest(k, xs))'),
                 0, id='prints-instead-of-returning'),
])
def test_top_k_returns_descending_elements_selected_using_heapq(code, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny kodu')
    _check('ds-topk-kod', None if code is None else f'```python\n{code}\n```', expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('E = 7/2, Var = 35/12', 1),
    (r'**E(X)** = 3.50; **Var(X)** = \frac{35}{12} \approx 2,9167', 1),
    ('E = 3,5, Var = 2,92', 1),
    ('E = 3,5, Var = 2,91', 0.5),
    ('E = 2,9167, Var = 3,5', 0),
    ('E = -3,5, Var = 35/12', 0.5),
    ('E = 3,5 albo 4, Var = 35/12', 0.5),
    ('Var = 35/12', 0.5),
    ('E = 7/2, Var = 35/12; E = 4', 0.5),
    ('3,5 oraz 2,9167', 0),
    ('2,9167 oraz 3,5', 0),
])
def test_die_moments_score_each_labelled_numeric_result(answer, expected):
    _check('prob-wartosc-oczekiwana', answer, expected)


_RULE_ACTIVATION = ('Gdy przesłanki obu reguł są spełnione, obie mogą wejść do agendy; '
                    'to strategia silnika decyduje, które uruchomić.')
_RULE_PRIORITY = 'Nadaj regułom jawne priorytety i wybieraj tę o najwyższym priorytecie.'
_RULE_TIE = 'Przy remisie wybieraj regułę o niższym stałym identyfikatorze.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_RULE_ACTIVATION} {_RULE_PRIORITY} {_RULE_TIE}', 1),
    ('Silnik może wykonać obie pasujące reguły i późniejsza może nadpisać wynik wcześniejszej. '
     'Skonfiguruj stały porządek A przed B i zatrzymuj się po pierwszej pasującej regule.', 1),
    (f'{_RULE_ACTIVATION} {_RULE_PRIORITY}', 2 / 3),
    (_RULE_ACTIVATION, 1 / 3),
    (f'{_RULE_PRIORITY} {_RULE_TIE}', 2 / 3),
    (f'{_RULE_ACTIVATION} {_RULE_PRIORITY} Dla jednakowych priorytetów porównaj alfabetycznie nazwy reguł.', 1),
    (f'{_RULE_ACTIVATION} {_RULE_PRIORITY} Tie break ustal na podstawie stałego numeru reguły.', 1),
    (f'{_RULE_ACTIVATION} Wybierz zwycięzcę losowo.', 1 / 3),
    ('Każdy silnik zawsze wykonuje tylko pierwszą dopasowaną regułę. ' + _RULE_PRIORITY, 1 / 3),
    (_RULE_ACTIVATION + ' Każdy silnik zawsze wykonuje tylko pierwszą dopasowaną regułę. '
     + _RULE_PRIORITY, 1 / 3),
    ('Agenda, priorytet, konflikt, deterministyczny, remis, wersjonowanie, testy regresyjne.', 0),
    ('Testy regresyjne zagwarantują identyczny wynik.', 0),
])
def test_rule_engine_distinguishes_execution_policy_and_deterministic_resolution(answer, expected):
    _check('wniosk-u-kolejnosc-regul', answer, expected)


_CAT_CASES = 'M: kot, D: kota, C: kotu, B: kota, N: kotem, Ms: kocie, W: kocie'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'`{_CAT_CASES}`', 1),
    ('\n'.join(f'- **{field.partition(":")[0]}:**{field.partition(":")[2]}'
               for field in _CAT_CASES.split(', ')), 1),
    (_CAT_CASES.replace('M: kot, D: kota', 'M: kota, D: kot'), 5 / 7),
    (_CAT_CASES.replace('C: kotu', 'C: kota'), 6 / 7),
    (_CAT_CASES.replace('C: kotu', 'C: kotu albo kotem'), 6 / 7),
    (_CAT_CASES.replace('C: kotu', 'C: kotu, C: kotem'), 6 / 7),
    (_CAT_CASES.replace('C: kotu', 'C: kotu nie jest poprawne'), 6 / 7),
    (_CAT_CASES.replace('C: kotu', 'C: kotu, kotem'), 6 / 7),
    ('C: kotu', 1 / 7),
    ('kot, kota, kotu, kota, kotem, kocie, kocie', 0),
])
def test_cat_declension_scores_each_unambiguous_case_form(answer, expected):
    _check('pl-gramatyka-przypadki', answer, expected)


_YAML_NULL = 'W schemacie Core wszystkie trzy zapisy oznaczają null.'
_YAML_MISSING = 'Brak klucza oznacza, że nie ma go w mapie; dla pustego napisu klucz jest obecny z wartością `""`.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_YAML_NULL} {_YAML_MISSING} Sprawdź `"klucz" in mapa`.', 1),
    ('Te trzy formy zostaną odczytane jako None. Nieobecny klucz nie należy do słownika, '
     "a `''` to pusty łańcuch przy obecnym kluczu. Użyj `mapa.get(klucz, sentinel)` z unikatowym sentinelem.", 1),
    (_YAML_NULL, 1 / 3),
    ('`opcja:` → None; `opcja: ~` → None; `opcja: null` → None.', 1 / 3),
    ('`opcja:` → None; `opcja: ~` → pusty string; `opcja: null` → None.', 0),
    (_YAML_MISSING, 1 / 3),
    ('Sprawdź `mapa.containsKey(klucz)`.', 1 / 3),
    (f'{_YAML_NULL} {_YAML_MISSING} Wystarczy `mapa.get(klucz)`.', 2 / 3),
    (f'{_YAML_NULL} {_YAML_MISSING} Sprawdź tylko `if mapa[klucz]`.', 2 / 3),
    (f'{_YAML_NULL} Pusty napis i brak klucza to to samo.', 1 / 3),
    (f'{_YAML_NULL} `klucz: ~` to jednak pusty napis.', 0),
    ('Wszystkie trzy zapisy nie oznaczają null.', 0),
    ('Równoważne, wartość pusta, klucza nie ma, pusty napis, operator in.', 0),
    ('Null, brak klucza i pusty napis to ta sama wartość.', 0),
])
def test_yaml_null_checks_equivalent_forms_empty_string_and_key_presence(answer, expected):
    _check('yaml-v-wartosc-null', answer, expected)


_REVERSE_COPY = """def reverse_list(xs):
    out = list(xs)
    out.reverse()
    return out
"""
_REVERSE_INDEX = """def reverse_list(xs):
    return [xs[i] for i in range(len(xs) - 1, -1, -1)]
"""


@pytest.mark.parametrize(('code', 'expected'), [
    pytest.param(None, 1, id='reference'),
    pytest.param(_REVERSE_COPY, 1, id='reverse-on-copy'),
    pytest.param(_REVERSE_INDEX, 1, id='descending-indices'),
    pytest.param('def reverse_list(xs):\n    xs.reverse()\n    return xs', 0.5, id='correct-output-mutates'),
    pytest.param(_REVERSE_COPY.replace('return out', 'return out[:-1]'), 0.5, id='preserves-but-truncates'),
    pytest.param('def reverse_list(xs):\n    return list(xs)', 0.5, id='preserves-but-does-not-reverse'),
    pytest.param('def reverse_list(xs):\n    xs.reverse()\n    return xs[:-1]', 0, id='mutates-and-truncates'),
    pytest.param('def reverse_list(xs):\n    print(xs)', 0, id='prints-instead-of-returning'),
    pytest.param('def reverse_list(xs):\n    return list(reversed(xs))', 0, id='uses-banned-reversed'),
    pytest.param('def reverse_list(xs):\n    return xs[::-1]', 0, id='uses-banned-slice'),
])
def test_reverse_list_scores_output_and_preservation_separately(code, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny kodu')
    _check('debug-kolejka', None if code is None else f'```python\n{code}\n```', expected)


_DEFECT_COMPLEMENT = 'Przechodzi 90% × 95% = 85,5% wszystkich sztuk, więc odejmujemy to od 100%.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('Wynik: 14,5%. Pierwsza psuje 10 na 100, a druga 5% z ocalałych 90, czyli 4,5 na 100.', 1),
    (r'Odsetek braków: \(\frac{29}{200}\). ' + _DEFECT_COMPLEMENT, 1),
    ('10% + 0,90 · 5% = 14,5%.', 1),
    (r'Przeżywalność to \(0{,}90\cdot0{,}95 = 0{,}855\), czyli 85,5% jest dobrych. '
     r'Dla braków dostajemy \[1-0{,}855=0{,}145.\]', 1),
    ('14,5%', 0.5),
    (_DEFECT_COMPLEMENT, 0.5),
    (_DEFECT_COMPLEMENT + ' Wynik: 15%.', 0.5),
    ('Wynik: 14,5%. Tę wartość dostaję, dodając 10% i 5% z całej partii.', 0.5),
    ('Wynik: 14,5%. Ostatecznie: 15%.', 0),
    ('Mnożenie, warunkowe, 0,855, 14,5, niezależność.', 0),
    ('Odsetek poprawnych sztuk: 14,5%.', 0),
    ('Nie 14,5%, lecz 15%; obie maszyny psują swój odsetek z całej partii.', 0),
])
def test_two_stage_defects_score_conditional_calculation_and_conclusion(answer, expected):
    _check('prawd-u-dwa-etapy-bez-zalozenia', answer, expected)


_PQ_NEGATION = 'Negacja P: ani 7, ani 8 nie jest parzysta.'
_PQ_COUNTERMODEL = 'Dla dwóch prawdziwych składników zarówno alternatywa, jak i koniunkcja są prawdziwe.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'P: prawda; Q: fałsz. {_PQ_COUNTERMODEL} {_PQ_NEGATION}', 1),
    ('**P** jest prawdziwe, **Q** jest fałszywe. Negacja alternatywy to koniunkcja zaprzeczeń. '
     'Zaprzeczenie P: 7 i 8 są nieparzyste.', 1),
    (r'P = X \vee Y: „7 lub 8” — prawda. Q = X \wedge Y: „7 i 8” — fałsz. '
     r'Dokładnie jedno z P i Q jest prawdziwe. \(\lnot(X \vee Y)\iff\lnot X\wedge\lnot Y\). '
     'Ani liczba 8, ani liczba 7 nie jest parzysta.', 1),
    ('P: fałsz; Q: prawda.', 0),
    ('P: prawda; Q: prawda.', 0.25),
    ('P: prawda; Q: fałsz.', 0.5),
    (_PQ_COUNTERMODEL, 0.25),
    (_PQ_NEGATION, 0.25),
    ('Negacja P: ani 7, ani 7 nie jest parzysta.', 0),
    ('Negacja P: 7 i 8 nie są nieparzyste.', 0),
    ('P: prawda; Q: fałsz. Negacja P: 7 jest nieparzysta lub 8 jest nieparzysta.', 0.5),
    ('P: prawda; Q: fałsz. ' + _PQ_NEGATION + ' Negacją P jest jednak zdanie Q.', 0.5),
    ('P: prawda; P: fałsz; Q: fałsz.', 0.25),
    ('Prawda, fałsz, de Morgan, nieparzysta i koniunkcja.', 0),
])
def test_or_and_scores_truth_values_explanation_and_actual_negation(answer, expected):
    _check('wniosk-u-zdanie-i-jego-negacja', answer, expected)


_PASSIVE_SUBJECT = 'Podmiot jest domyślny: on, człowiek wybrany na przewodniczącego.'
_PASSIVE_AGENT = 'Czynność wykonują wybierający; z samego zdania nie wiadomo, kto głosował.'
_PASSIVE_REASON = 'Strona bierna pozwala pominąć wykonawcę i nie ma tu frazy „przez kogo”.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_PASSIVE_SUBJECT} {_PASSIVE_AGENT} {_PASSIVE_REASON}', 1),
    ('Domyślne „on” odnosi się do osoby, którą wybrano. Nie podano, kto wybierał, '
     'bo postać bierna nie wymaga wskazania sprawcy.', 1),
    ('Podmiot jest ukryty. Sprawca nie został wymieniony. '
     'W konstrukcji biernej uwaga skupia się na osobie poddanej czynności.', 1),
    (_PASSIVE_SUBJECT, 1 / 3),
    (_PASSIVE_AGENT, 1 / 3),
    ('Czynność wykonują uprawnieni, np. delegaci, ale nie zostali nazwani.', 1 / 3),
    (_PASSIVE_REASON, 1 / 3),
    (f'{_PASSIVE_SUBJECT} Podmiot sam siebie wybiera. {_PASSIVE_REASON}', 2 / 3),
    (f'Zdanie nie ma żadnego podmiotu. {_PASSIVE_AGENT} {_PASSIVE_REASON}', 2 / 3),
    (f'{_PASSIVE_SUBJECT} {_PASSIVE_AGENT} Jest to strona czynna.', 2 / 3),
    ('Podmiotem jest komisja, a wykonawcą przewodniczący.', 0),
    ('Końcówka, bierna, wykonawca, pomija, brak, forma domyślna.', 0),
])
def test_passive_sentence_distinguishes_subject_unknown_agent_and_omission(answer, expected):
    _check('pl-h-strona-bierna-podmiot', answer, expected)


_MIXED_XML = '```xml\n<p>Przed <b>ważnym</b> i <i>innym</i> zdaniem.</p>\n```'
_MIXED_SCHEMA = (
    '```xml\n<xs:complexType mixed="true"><xs:choice minOccurs="0" maxOccurs="unbounded">'
    '<xs:element name="b" type="xs:string"/><xs:element name="i" type="xs:string"/>'
    '</xs:choice></xs:complexType>\n```'
)
_MIXED_PROCESS = 'Czytaj węzły tekstowe i elementy w kolejności dokumentu oraz zachowuj znaczące spacje.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_MIXED_XML}\n{_MIXED_SCHEMA}\n{_MIXED_PROCESS}', 1),
    ('W akapicie przeplataj tekst bezpośrednio z elementami `<b>` i `<i>`. '
     'W XSD ustaw `mixed="true"` dla `complexType` i zadeklaruj b i i w powtarzalnym `xs:choice`. '
     'Przetwarzanie ma odtwarzać kolejność tekstu i znaczników.', 1),
    (_MIXED_XML, 0.25),
    (_MIXED_SCHEMA, 0.5),
    (_MIXED_PROCESS, 0.25),
    ('Parser strumieniowy zwraca naprzemienne zdarzenia tekstowe i elementy; trzeba obsłużyć oba rodzaje.', 0.25),
    (_MIXED_XML.replace('```xml\n', '```xml\n<?xml version="1.0"?>\n'), 0.25),
    (_MIXED_SCHEMA.replace('mixed="true"', 'mixed="false"'), 0.25),
    (_MIXED_SCHEMA.replace(' maxOccurs="unbounded"', ''), 0.25),
    (_MIXED_SCHEMA.replace('name="i"', 'name="text"'), 0.25),
    ('```xml\n<p><b>x</b><i>y</i></p>\n```\n' + _MIXED_PROCESS, 0.25),
    ('mixed, tekst, element, choice, kolejność, znaczące białe znaki.', 0),
    (_MIXED_PROCESS + ' Tekst można czytać osobno i ignorować kolejność znaczników.', 0),
])
def test_xml_mixed_content_scores_xml_type_inline_children_and_processing(answer, expected):
    _check('xml-u-mieszany-model', answer, expected)


_JOSEPHUS_WHILE = """def jozefat(n, k):
    survivor, size = 0, 1
    while size <= n:
        survivor = (survivor + k) % size
        size += 1
    return survivor + 1
"""
_JOSEPHUS_FOR = """def jozefat(n, k):
    survivor = 1
    for size in range(2, n + 1):
        survivor = (survivor - 1 + k) % size + 1
    return survivor
"""
_JOSEPHUS_LINES = 'print(jozefat(41, 3))\nprint(jozefat(100, 7))\n'


@pytest.mark.parametrize(('code', 'expected'), [
    pytest.param(None, 1, id='reference'),
    pytest.param(_JOSEPHUS_WHILE + _JOSEPHUS_LINES, 1, id='while-loop'),
    pytest.param(_JOSEPHUS_FOR + 'for people, step in [(41, 3), (100, 7)]:\n    print(jozefat(people, step))',
                 1, id='one-based-and-demo-loop'),
    pytest.param(_JOSEPHUS_FOR, 2 / 3, id='omits-demonstrations'),
    pytest.param(_JOSEPHUS_FOR + _JOSEPHUS_LINES + 'print("done")', 2 / 3, id='prints-extra-line'),
    pytest.param(_JOSEPHUS_FOR + 'print(31)\nprint(50)', 2 / 3, id='hardcodes-stdout'),
    pytest.param('def jozefat(n,k):\n    return {41: 31, 100: 50}.get(n, 1)\n' + _JOSEPHUS_LINES,
                 1 / 3, id='demo-calls-without-general-function'),
    pytest.param('def jozefat(n,k):\n    return 1 if n == 1 else (jozefat(n-1,k)-1+k)%n+1\n' + _JOSEPHUS_LINES,
                 2 / 3, id='recursive'),
    pytest.param('def jozefat(n,k):\n    people = list(range(1,n+1))\n    i = 0\n'
                 '    while len(people) > 1:\n        i = (i+k-1)%len(people)\n        people.pop(i)\n'
                 '    return people[0]\n' + _JOSEPHUS_LINES, 2 / 3, id='materializes-people'),
    pytest.param('print(31)\nprint(50)', 0, id='stdout-without-function'),
])
def test_josephus_scores_function_method_and_actual_demo_calls(code, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny kodu')
    _check('v-top-jozefat-python', None if code is None else f'```python\n{code}\n```', expected)


_EXTRAPOLATION_SCOPE = 'Rok 2035 leży poza zakresem obserwacji, więc danych nie da się użyć do sprawdzenia tego odcinka trendu.'
_EXTRAPOLATION_SHIFT = 'Rynek może się nasycić, a prosta nadal przewiduje nieograniczony wzrost.'
_EXTRAPOLATION_BACKTEST = 'Zrób backtest na późniejszym okresie odłożonym w całości od dopasowania.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_EXTRAPOLATION_SCOPE} {_EXTRAPOLATION_SHIFT} {_EXTRAPOLATION_BACKTEST}', 1),
    ('Po dekadzie mogą zmienić się regulacje rynku i sprzedaż może dojść do granicy nasycenia. '
     'Ogranicz prognozę do krótszego horyzontu.', 1),
    (_EXTRAPOLATION_SCOPE, 1 / 3),
    (_EXTRAPOLATION_BACKTEST, 1 / 3),
    ('Nie wykraczaj z prognozą poza horyzont potwierdzony na wcześniejszych odcinkach.', 1 / 3),
    (f'{_EXTRAPOLATION_SHIFT} {_EXTRAPOLATION_BACKTEST}', 2 / 3),
    (f'{_EXTRAPOLATION_SCOPE} {_EXTRAPOLATION_SHIFT} Waliduj wyłącznie na danych użytych do dopasowania.', 2 / 3),
    (f'{_EXTRAPOLATION_SCOPE} To punkt poza zakresem danych, czyli ekstrapolacja.', 1 / 3),
    ('Trend, zakres, zmiany rynku, walidacja, holdout, przedział.', 0),
    ('Model liniowy zawsze daje trafną prognozę, jeśli dobrze pasował do zbioru uczącego.', 0),
])
def test_extrapolation_needs_two_distinct_reasons_and_a_real_safeguard(answer, expected):
    _check('stat-pulapka-ekstrapolacja', answer, expected)


_RULE_INCONSISTENCY = 'Baza jest niespójna: nie ma modelu spełniającego oba zdania.'
_RULE_DERIVATION = 'Z A i A → B wyprowadzasz B, a w faktach masz też ¬B.'
_RULE_SAT = 'Uruchom solver SAT dla wszystkich faktów i reguł; UNSAT oznacza sprzeczność.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_RULE_INCONSISTENCY} {_RULE_DERIVATION} {_RULE_SAT}', 1),
    ('To sprzeczny zbiór: A jest prawdziwe, B fałszywe, więc implikacja A → B jest fałszywa. '
     'Sprawdź tabelą prawdy, czy istnieje choć jedno wartościowanie spełniające całą bazę.', 1),
    (_RULE_INCONSISTENCY, 1 / 3),
    (_RULE_DERIVATION, 1 / 3),
    ('A -> B i A i nie B nie mogą być jednocześnie prawdziwe.', 1 / 3),
    (_RULE_SAT, 1 / 3),
    (f'{_RULE_INCONSISTENCY} {_RULE_DERIVATION} Trzeba to zwalidować.', 2 / 3),
    (f'{_RULE_INCONSISTENCY} {_RULE_DERIVATION} SAT oznacza sprzeczność.', 2 / 3),
    ('Zbiór jest spójny, bo nowszy fakt zawsze unieważnia regułę.', 0),
    ('Niespójny, równoważna, wynika wszystko, walidacja konsystencji.', 0),
])
def test_rule_and_fact_checks_inconsistency_derivation_and_detection(answer, expected):
    _check('wniosk-v-regula-a-wyjatek', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('`koń, mąż, hałas, żółw, wieża`', 1),
    ('kań, mąż, hałas, żółw, wieka', 1),
    ('1) koń, 2) mąż, 3) hałas, 4) żółw, 5) wieża', 1),
    ('koń, mąż, hałas, żółw, wieża.', 1),
    ('koń, mąż, hałaś, żółw, wieża', 0.8),
    ('kon, maz, halas, zolw, wieza', 0),
    ('koń, mąż, , żółw, wieża', 0.8),
    ('koń, mąż', 0.4),
    ('2) koń, 1) mąż, 3) hałas, 4) żółw, 5) wieża', 0.6),
    ('koń\nmąż\nhałas\nżółw\nwieża', 0),
    ('koń, mąż, hałas, żółw, wieża albo wieka', 0.8),
])
def test_spelling_scores_each_word_in_its_comma_separated_slot(answer, expected):
    _check('pl-ortografia', answer, expected)


_CDATA = 'Umieść fragment jako `<![CDATA[<b>A & B</b>]]>` w treści elementu.'
_ESCAPED_XML = 'W zwykłej treści zamień `<` na `&lt;`, a `&` na `&amp;`.'
_CDATA_PARSE = 'W CDATA zapis pozostaje dosłowny; w zwykłym tekście parser rozwija referencje znakowe.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_CDATA} {_ESCAPED_XML} {_CDATA_PARSE}', 1),
    ('Wstaw HTML do sekcji CDATA bez uciekania znaków albo zapisz `<` jako `&#60;` i `&` jako `&#x26;`. '
     'CDATA nie interpretuje encji, a zapisane referencje parser zamienia na znaki.', 1),
    (_CDATA, 1 / 3),
    (_ESCAPED_XML, 1 / 3),
    (_CDATA_PARSE, 1 / 3),
    (f'{_CDATA_PARSE} Po parsowaniu trzeba dodatkowo zdekodować encje.', 0),
    (f'{_CDATA} Zamień `<` na `&lt;`. {_CDATA_PARSE}', 2 / 3),
    (f'{_CDATA} Zamień `<` na `&amp;`, a `&` na `&lt;`. {_CDATA_PARSE}', 2 / 3),
    (f'{_CDATA} {_ESCAPED_XML} Parser interpretuje HTML w sekcji CDATA jako węzły XML.', 2 / 3),
    ('CDATA, encje, literalny, kończy blok.', 0),
    ('Escapuj wyłącznie `>` jako `&gt;`; oba pozostałe znaki są dozwolone bez zmian.', 0),
])
def test_xml_cdata_scores_both_encodings_and_parser_semantics(answer, expected):
    _check('xml-h-cdata-vs-escape', answer, expected)


_TOTAL_INDEX = """def total(xs):
    result = 0
    for i in range(len(xs)):
        result += xs[i]
    return result
"""


@pytest.mark.parametrize(('code', 'expected'), [
    pytest.param(None, 1, id='reference'),
    pytest.param('def total(xs):\n    return sum(xs)', 1, id='builtin-sum'),
    pytest.param(_TOTAL_INDEX, 1, id='uses-all-indices'),
    pytest.param(_TOTAL_INDEX.replace('len(xs)', 'len(xs) - 1'), 0, id='original-off-by-one'),
    pytest.param(_TOTAL_INDEX.replace('len(xs)', 'len(xs) + 1'), 0, id='out-of-bounds'),
    pytest.param('def total(xs):\n    return sum(set(xs))', 0, id='drops-duplicates'),
    pytest.param('def total(xs):\n    return int(sum(xs))', 0, id='truncates-fractional-sum'),
    pytest.param('def total(xs):\n    return sum(xs if len(xs) < 4 else xs[:-1])', 0, id='only-sums-short-lists'),
    pytest.param('def total(xs):\n    print(sum(xs))', 0, id='prints-instead-of-returning'),
])
def test_total_scores_general_numeric_list_sum(code, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny kodu')
    _check('debug-off-by-one', None if code is None else f'```python\n{code}\n```', expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('P: 50,7%', 1),
    ('`P: 50.7 %`', 1),
    ('**P:** 50,7%', 1),
    ('P: 50,6%', 0),
    ('P: 50,8%', 0),
    ('P: 50,73%', 0),
    ('P: 50,7', 0),
    ('P: 0,507', 0),
    ('50,7%', 0),
    ('P: 50,7%. P: 60,0%.', 0),
    ('Nie P: 50,7%; P: 49,3%.', 0),
])
def test_birthday_probability_requires_exactly_one_labelled_tenth_of_a_percent(answer, expected):
    _check('u-top-urodziny-23', answer, expected)


_RELATION_CHAIN = 'W sumie można połączyć jeden krok z R i drugi z S, ale potrzebnego skrótu nie ma.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'R = {{(1,2)}}; S = {{(2,3)}}. {_RELATION_CHAIN}', 1),
    (r'R = \{(x,y),(y,z),(x,z)\}, S = \{(z,w)\}. '
     'Pierwszy krok jest z R, drugi z S, więc dla (y,z) i (z,w) brakuje (y,w) w unii.', 1),
    ('R: a → b; S: b → c. W sumie są (a,b) i (b,c), lecz nie ma (a,c).', 1),
    ('R={(1,2)}, S={(2,3)}', 0.5),
    (_RELATION_CHAIN, 0.5),
    (f'R = {{(1,2),(2,3)}}; S = {{(4,5)}}. {_RELATION_CHAIN}', 0.5),
    ('R={(1,2),(1,3)}; S={(2,3)}. Obie relacje są przechodnie, a suma też.', 0),
    ('R={(1,2)}; S={(3,2)}. Kontrprzykład.', 0),
    ('Kontrprzykład, para, sklejenie, suma, brakuje.', 0),
])
def test_union_of_relations_requires_a_real_counterexample_and_explanation(answer, expected):
    _check('wniosk-u-rozklad-nie-wynika-ze-zbioru', answer, expected)


_CHAIN_RESULTS = 'Po usunięciu: PRGRMWNIE. Po odwróceniu: EINWMRGRP. Pierwsza: E, ostatnia: P.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (_CHAIN_RESULTS, 1),
    ('**Po odwróceniu:** `EINWMRGRP`\n**Po usunięciu A i O:** `PRGRMWNIE`\nPierwsza: E; ostatnia: P.', 1),
    ('PRGRMWNIE → EINWMRGRP. Pierwsza litera: E. Ostatnia litera: P.', 1),
    (_CHAIN_RESULTS.replace('PRGRMWNIE', 'PROGRAMWNIE'), 0.75),
    (_CHAIN_RESULTS.replace('EINWMRGRP', 'EINWMGRP'), 0.75),
    ('Po usunięciu: PRGRMWNIE.', 0.25),
    ('Po odwróceniu: EINWMRGRP.', 0.25),
    ('Pierwsza: E, ostatnia: P.', 0.5),
    (_CHAIN_RESULTS.replace('Pierwsza: E', 'Pierwsza: E albo A'), 0.75),
    (_CHAIN_RESULTS + ' Po odwróceniu: EINWMGRP.', 0.75),
    ('Po usunięciu: EINWMRGRP. Po odwróceniu: PRGRMWNIE. Litery: R, Z.', 0),
])
def test_instruction_chain_checks_all_four_bound_results(answer, expected):
    _check('instr-u-lancuch-przeksztalcen', answer, expected)


_CSV_ROW = '7,Ala,"miła,spokojna"'
_CSV_REASON = 'Przecinek w niecytowanym opisie rozdziela „miła” i „spokojna” na dwa pola.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_CSV_REASON}\n`{_CSV_ROW}`', 1),
    ('Nagłówek nie zmienia separatora; przecinek rozdziela pola również wewnątrz niezacytowanego opisu.\n'
     '```csv\n"7","Ala","miła,spokojna"\n```', 1),
    (_CSV_ROW, 0.5),
    (_CSV_REASON, 0.5),
    ('Każde wystąpienie separatora — przecinka — kończy pole poza cudzysłowami.', 0.5),
    (f"{_CSV_REASON}\n7,Ala,'miła,spokojna'", 0.5),
    (f'{_CSV_REASON}\n7,Ala,"miła, spokojna"', 0.5),
    (f'{_CSV_REASON}\n7,Ala,miła,spokojna', 0.5),
    ('Przyczyna: parser dzieli po spacjach.\n' + _CSV_ROW, 0.5),
    ('4 pola, separator, cudzysłów, poprawnie.', 0),
    ('Nagłówek każe parserowi scalić opis. `7,Ala,miła,spokojna`', 0),
])
def test_csv_comma_checks_the_explanation_and_three_parsed_fields(answer, expected):
    _check('csv-v-przecinek-w-polu', answer, expected)


@pytest.mark.parametrize(('query', 'expected'), [
    (None, 1),
    ('SELECT l.id FROM logi AS l ORDER BY l.czas DESC LIMIT 3 OFFSET 0', 1),
    ('WITH r AS (SELECT id, ROW_NUMBER() OVER (ORDER BY czas DESC) AS n FROM logi) '
     'SELECT id FROM r WHERE n <= 3 ORDER BY n', 1),
    ('SELECT id FROM logi ORDER BY id DESC LIMIT 3', 0),
    ('SELECT id FROM logi WHERE poziom <> \'WARN\' ORDER BY czas DESC LIMIT 3', 0),
    ('SELECT id FROM logi WHERE czas >= 400 ORDER BY czas DESC LIMIT 3', 0),
    ('SELECT id FROM logi ORDER BY czas ASC LIMIT 3', 0),
    ('SELECT id, czas FROM logi ORDER BY czas DESC LIMIT 3', 0),
    ('SELECT id FROM logi ORDER BY czas DESC', 0),
    ('SELECT 6 AS id UNION ALL SELECT 5 UNION ALL SELECT 4', 0),
])
def test_sqlite_latest_three_uses_time_and_all_levels_on_different_tables(query, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny SQL')
    _check('sqlite-indeksy', None if query is None else f'```sql\n{query}\n```', expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('**det = −14**', 1),
    (r'\(\det = -14{,}0\)', 1),
    ('det = -14 (3·6 − 8·4)', 1),
    ('det = 14', 0),
    ('det = -14,5', 0),
    ('det = 14, a nie -14', 0),
    ('det = -14; det = 14', 0),
    ('Wyznacznik to -14', 0),
    ('-14', 0),
    ('det = -14%', 0),
])
def test_determinant_checks_one_signed_labelled_result(answer, expected):
    _check('mat-wyznacznik-2x2', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('Koszty zrównają się po 5 godzinach. Przy krótkiej pracy tańsza jest pierwsza firma.', 1),
    ('Po pięciu godzinach koszt jest równy. Na krótki czas tańsza jest pierwsza oferta.', 1),
    ('Po pięciu godzinach zapłacimy tyle samo; poniżej 5 h mniej kosztuje oferta bez opłaty stałej.', 1),
    ('200h = 120h + 400 ⇒ h = 5. Dla h < 5 pierwsza firma jest tańsza.', 1),
    ('Równość po 5 godzinach.', 0.5),
    ('Przy krótkiej pracy pierwsza firma jest tańsza.', 0.5),
    ('Równość przy 6 godzinach. Przy krótkiej pracy pierwsza firma jest tańsza.', 0.5),
    ('Równość przy 5 godzinach. Przy krótkiej pracy druga firma jest tańsza.', 0.5),
    ('Równość przy 5 godzinach. Przy krótkiej pracy tańsza jest pierwsza albo druga firma.', 0.5),
    ('Równość przy 5 godzinach albo 6 godzinach. Przy krótkiej pracy tańsza jest pierwsza firma.', 0.5),
    ('Równość przy 5 minutach. Przy krótkiej pracy tańsza jest druga firma.', 0),
    ('Równość przy -5 godzinach.', 0),
    ('Koszt nie jest równy przy 5 godzinach.', 0),
    ('5 godzin, 1000 zł, stawka godzinowa, bez opłaty stałej.', 0),
])
def test_renovation_rates_scores_break_even_and_short_job_separately(answer, expected):
    _check('rozum-h-ryczalt-czy-godziny', answer, expected)


_FLEXIBLE_DUTIES = (
    'Elastyczny grafik pomaga łączyć zadania. Rano można przyjąć pilne zlecenia. '
    'Potem da się zmienić plan dnia. Jasne cele przynoszą efekty.'
)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (_FLEXIBLE_DUTIES, 1),
    ('**Plany da się zmieniać zależnie od zadań.** Elastyczny grafik ułatnia życie! '
     'Rano ustalam priorytety. Jasne cele przynoszą efekty.', 1),
    (_FLEXIBLE_DUTIES.replace('Rano można', 'Elastycznie można'), 0.8),
    (_FLEXIBLE_DUTIES.replace('Rano można', 'Rano warto'), 0.8),
    (_FLEXIBLE_DUTIES.replace('przynoszą efekty', 'dają rezultat'), 0.8),
    (_FLEXIBLE_DUTIES + ' Nadmiar daje efekty.', 0.8),
    ('Ala piecze chleb. Eryk je ser. Pies hasa. Ruch daje efekty.', 0.8),
    ('Elastyczny grafik pomaga. Elastyczny plan daje czas. Elastyczny tryb upraszcza zadania. Elastyczny rytm daje spokój.', 0.6),
    ('W pracy.', 0),
    ('', 0),
])
def test_flexible_duties_scores_topic_and_each_sentence_constraint(answer, expected):
    _check('instr-u-kazde-zdanie-inne', answer, expected)


_CSV_BOM_CAUSE = 'Plik zaczyna się od znacznika BOM.'
_CSV_BOM_EFFECT = r'Po zwykłym dekodowaniu nazwa pierwszej kolumny to \ufeffid zamiast id.'
_CSV_BOM_FIX = "Odczytaj plik z encoding='utf-8-sig'."


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_CSV_BOM_CAUSE} {_CSV_BOM_EFFECT} {_CSV_BOM_FIX}', 1),
    ('Nagłówek pliku poprzedza Byte Order Mark. Znak U+FEFF pozostaje w nazwie pierwszej kolumny; '
     r'usuń początkowe `\ufeff` z nazwy nagłówka.', 1),
    ('Plik zaczyna się od bajtów EF BB BF. Przy prostym dekodowaniu znak jest dołączony do nazwy pierwszej '
     'kolumny. Ustaw kodowanie odczytu na UTF-8-SIG.', 1),
    ("CSV zawiera średniki, a skrypt używa przecinków. Cały nagłówek trafia do jednej kolumny "
     'o nazwie id;nazwa. Wczytaj z `sep=";"`.', 1),
    ("Nagłówek ma końcową spację. Nazwa kolumny to `id ` zamiast `id`. "
     'Usuń spacje z nazw przez `df.columns.str.strip()`.', 1),
    (_CSV_BOM_CAUSE, 1 / 3),
    (_CSV_BOM_EFFECT, 1 / 3),
    (_CSV_BOM_FIX, 1 / 3),
    (f'{_CSV_BOM_CAUSE} {_CSV_BOM_EFFECT} Odczytaj w standardowym UTF-8.', 2 / 3),
    (f'{_CSV_BOM_CAUSE} BOM nie zmienia nagłówka. {_CSV_BOM_FIX}', 2 / 3),
    (f'{_CSV_BOM_CAUSE} {_CSV_BOM_EFFECT} Zapisz plik z encoding="utf-8-sig".', 2 / 3),
    ('BOM, nagłówek, niewidoczny, encoding.', 0),
    ('To przecinek w nagłówku. Odczytaj z kodowaniem CP1250.', 0),
    ('Nie używaj utf-8-sig do odczytu.', 0),
    ('W CSV są średniki, ale skrypt szuka przecinków. Odczytaj z UTF-8-SIG.', 1 / 3),
])
def test_csv_bom_separates_file_marker_header_effect_and_fix(answer, expected):
    _check('csv-h-bom-utf8', answer, expected)


_RECONCILE = (
    'SELECT k.id FROM konta k LEFT JOIN operacje o ON o.id_konta = k.id '
    'GROUP BY k.id, k.saldo HAVING k.saldo <> COALESCE(SUM(o.kwota), 0) ORDER BY k.id'
)


@pytest.mark.parametrize(('query', 'expected'), [
    (None, 1),
    ('SELECT k.id FROM konta k WHERE k.saldo <> IFNULL('
     '(SELECT SUM(o.kwota) FROM operacje o WHERE o.id_konta = k.id), 0) ORDER BY 1', 1),
    ('WITH s AS (SELECT id_konta, SUM(kwota) AS suma FROM operacje GROUP BY id_konta) '
     'SELECT k.id FROM konta k LEFT JOIN s ON s.id_konta = k.id '
     'WHERE COALESCE(s.suma, 0) != k.saldo ORDER BY k.id ASC', 1),
    (_RECONCILE.replace(' <> ', ' < '), 0),
    (_RECONCILE.replace('SUM(o.kwota)', 'SUM(DISTINCT o.kwota)'), 0),
    (_RECONCILE.replace(' ORDER BY', ' OR COUNT(o.id) = 0 ORDER BY'), 0),
    ('SELECT id FROM konta WHERE id IN (3, 4) ORDER BY id', 0),
    (_RECONCILE.replace('LEFT JOIN', 'JOIN'), 0),
    (_RECONCILE.replace('SELECT k.id', 'SELECT k.id, k.saldo'), 0),
    (_RECONCILE + ' DESC', 0),
])
def test_sqlite_reconciliation_checks_both_directions_duplicates_and_empty_accounts(query, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny SQL')
    _check('sqlite-v-plan-zapytania', query, expected)


_AB = 'A·B = [[2,1],[4,3]]'
_BA = 'B·A = [[3,4],[1,2]]'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'**{_BA}**\n**{_AB}**', 1),
    ('A × B = [[2.0,1],[4,3]]; B * A = [[3,4],[1,2]]', 1),
    (_AB, 0.5),
    (_BA, 0.5),
    (f'A·B = [[2,1],[4,9]]\n{_BA}', 0.5),
    (f'{_AB}\n{_BA}\nA·B = [[9,1],[4,3]]', 0.5),
    (f'{_AB}\n{_BA}\n{_AB}', 1),
    (f'{_AB} albo [[9,1],[4,3]]\n{_BA}', 0.5),
    ('A·B = [[3,4],[1,2]], B·A = [[2,1],[4,3]]', 0),
    ('[[2,1],[4,3]], [[3,4],[1,2]]', 0),
    ('A·B = [[2,1],[4,3],[9,9]], B·A = [[3,4,1,2]]', 0),
    ('A·B = 99. Macierz przykładowa [[2,1],[4,3]]. B·A = 99. Przykład [[3,4],[1,2]].', 0),
])
def test_matrix_products_bind_each_explicit_two_by_two_result(answer, expected):
    _check('mat-mnozenie-nieprzemienne', answer, expected)


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    ('Wiek córki to 10 lat, bo 4x + 20 = 2(x + 20), więc x = 10.', 1),
    (r'Jeśli córka ma \(d\) lat, to \(2(d+20)=4d+20\). Córka ma dziesięć lat.', 1),
    ('Niech x oznacza obecny wiek córki. 4x + 20 = 2x + 40, więc x = 10.', 1),
    ('10 lat', 0.5),
    ('Córka ma 10 lat. Równanie: 4c + 20 = 2c + 20.', 0.5),
    ('Córka ma 5 lat. Równanie: 4c + 20 = 2(c + 20).', 0.5),
    ('Mama ma 10 lat, córka 5 lat.', 0),
    ('Córka za 20 lat będzie miała 10 lat.', 0),
    ('Córka ma 10 albo 5 lat. 4c + 20 = 2c + 20.', 0),
    ('Córka ma 10 lat. Córka ma teraz 5 lat.', 0),
    ('Córka ma 10 miesięcy.', 0),
])
def test_daughters_current_age_and_equation_score_independently(answer, expected):
    _check('rozum-pulapka-wiek', answer, expected)


_KOT = 'KOT ma 3 litery. 3 jest nieparzyste. Wynik: NIE. Błąd to pominięcie liczenia liter.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (_KOT, 1),
    ('K–O–T: trzy znaki → liczba nie jest parzysta → **NIE**. Można omyłkowo policzyć dwie litery.', 1),
    ('Liczba liter: 3\nParzystość: nieparzysta\nNIE\nPułapka: zamiana gałęzi TAK i NIE.', 1),
    ('Litery: K, O, T ⇒ 3.\nCzy liczba 3 jest parzysta? Nie.\nOdpowiadam: NIE.\n'
     'Częsty błąd to liczenie wyrazów zamiast liter.', 1),
    (_KOT.replace('ma 3 litery', 'ma 4 litery'), 0.75),
    (_KOT.replace('3 jest nieparzyste', '3 jest parzyste'), 0.75),
    (_KOT.replace('Wynik: NIE', 'Wynik: TAK'), 0.75),
    (_KOT.replace('Błąd to pominięcie liczenia liter.', ''), 0.75),
    (_KOT + ' Wynik: TAK.', 0.75),
    (_KOT.replace('Wynik: NIE', 'Wynik: NIE albo TAK'), 0.75),
    ('KOT ma 3 litery. 3 jest nieparzyste. Pułapka: odwrócenie strony kartki.', 0.5),
    ('KOT ma pięć liter. Jest parzyste. Wynik: TAK. Pułapka: odwrócenie kartki.', 0),
    ('NIE', 0.25),
])
def test_cat_instruction_checks_count_parity_branch_and_concrete_pitfall(answer, expected):
    _check('instr-u-wielopoziomowy-warunek', answer, expected)


_CSV_NEWLINE_REASON = (
    'W cytowanym polu znak nowej linii jest częścią wartości i nie kończy rekordu. '
    '`wc -l` liczy fizyczne linie, nie rekordy CSV.'
)
_CSV_NEWLINE_FIX = 'Przekaż otwarty plik do `csv.reader`, bez uprzedniego dzielenia na linie.'


@pytest.mark.parametrize(('answer', 'expected'), [
    (None, 1),
    (f'{_CSV_NEWLINE_REASON} {_CSV_NEWLINE_FIX}', 1),
    ('Wielowierszowe pole ujmuje się w cudzysłów; `wc -l` widzi fizyczne wiersze niezależnie od granic '
     'rekordów. Użyj `pandas.read_csv("dane.csv")`.', 1),
    ('Koniec wiersza w polu w cudzysłowie jest danymi. Parser powinien buforować następne linie i '
     'kończyć rekord dopiero poza cudzysłowem.', 1),
    ('Nowej linii nie należy uznawać za koniec rekordu wewnątrz cytowanego pola. Do odczytu użyj csv.reader.', 1),
    (f'{_CSV_NEWLINE_REASON} `splitlines()` nie wystarcza. Przekaż plik wprost do `csv.reader`.', 1),
    (_CSV_NEWLINE_REASON, 0.5),
    (_CSV_NEWLINE_FIX, 0.5),
    ('`wc -l` liczy fizyczne linie, a nie rekordy.', 0),
    (f'{_CSV_NEWLINE_REASON} Podziel plik przez `splitlines()` i każdy wiersz parsuj osobno.', 0.5),
    ('Cudzysłów nie pozwala na nową linię. Użyj `csv.reader` na otwartym pliku.', 0.5),
    ('Najpierw `splitlines()`, potem `csv.reader`.', 0),
    ('RFC 4180, cudzysłów, nowa linia, splitlines.', 0),
    ('Wyłącz obsługę cudzysłowów i dziel po każdej nowej linii.', 0),
])
def test_csv_newline_separates_record_explanation_and_quote_aware_reading(answer, expected):
    _check('csv-h-newline-w-polu', answer, expected)


_BALANCES = 'SELECT konto, SUM(kwota) AS stan FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto'


@pytest.mark.parametrize(('query', 'expected'), [
    (None, 1),
    ('SELECT konto, TOTAL(kwota) AS "stan" FROM operacje WHERE 40 >= ts GROUP BY konto ORDER BY 1', 1),
    ('WITH zakres AS (SELECT konto, kwota FROM operacje WHERE ts <= 40) '
     'SELECT konto, SUM(kwota) stan FROM zakres GROUP BY konto ORDER BY konto ASC', 1),
    (_BALANCES.replace('<=', '<'), 0),
    (_BALANCES.replace('<= 40', '<= 41'), 0),
    (_BALANCES.replace('SUM(kwota)', 'SUM(DISTINCT kwota)'), 0),
    ('SELECT konto, SUM(CASE WHEN ts <= 40 THEN kwota ELSE 0 END) AS stan '
     'FROM operacje GROUP BY konto ORDER BY konto', 0),
    (_BALANCES.replace('AS stan', 'AS saldo'), 0),
    (_BALANCES + ' DESC', 0),
    ('SELECT \'A\' AS konto, 90 AS stan UNION ALL SELECT \'B\', 50 ORDER BY konto', 0),
    (_BALANCES.replace('FROM operacje', ', COUNT(*) FROM operacje'), 0),
])
def test_sqlite_balance_checks_cutoff_scope_alias_and_repeated_operations(query, expected):
    if require_host_isolation():
        pytest.skip('brak izolacji wymaganej do oceny SQL')
    _check('sqlite-u-wybor-silnika', query, expected)
