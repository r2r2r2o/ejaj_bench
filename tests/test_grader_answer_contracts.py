"""Independent positive and negative controls for exact Channel B contracts."""
import pytest

from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.layer import spec_dla_taska
from localbench.v3.quality_bridge import evaluate_response_b


def score(key, answer):
    task = get_task(key)
    assert task is not None
    return evaluate_response_b(task, answer)[0]


@pytest.mark.parametrize('answer', ['x = 3, y = 1', 'y = 1,0; x = 6/2',
                                    r'\(x=\frac{9}{3},y=1\)'])
def test_system_reads_values_from_their_own_fields(answer):
    assert score('mat-uklad-macierzowy', answer) == 1


@pytest.mark.parametrize('answer', [r'Liczymy w 1 kroku, stała 3. x = \frac{8}{3}, y = \frac{10}{9}',
                                    'x=3, y=1 + 4', 'x=3, y=1\ny=2',
                                    'Stałe: x i y, liczby 3 i 1'])
def test_system_does_not_rescue_wrong_or_missing_conclusions(answer):
    assert score('mat-uklad-macierzowy', answer) < PASS_THRESHOLD


def test_precedence_uses_declared_final_result_not_discussed_number():
    tail = ' Licząc od lewej można dostać 9; przy domyślnych nawiasach mianownika 1.'
    assert score('mat-pulapka-kolejnosc', 'Wynik: 9.' + tail) == 1
    assert score('mat-pulapka-kolejnosc', 'Wynik: 41.' + tail) == 0
    assert score('mat-pulapka-kolejnosc', 'Omawiam 9, ale nie podaję wyniku.') < PASS_THRESHOLD


def test_simpson_binds_overall_winner_to_its_own_subquestion():
    base = ('Łagodni: X\nCiężcy: Y\nŁącznie: {}\n'
            'Simpson: nie — w warstwach wygrywają różne metody, więc nie ma wspólnego trendu do odwrócenia.')
    assert score('dane-pulapka-simpson', base.format('Y')) == 1
    assert score('dane-pulapka-simpson', base.format('X') + '\nY ma 55%.') < PASS_THRESHOLD
    assert score('dane-pulapka-simpson', base.format('Y') + '\nŁącznie: X') < PASS_THRESHOLD


def test_berkeley_binds_rates_by_department_and_sex():
    right = ('Na A: mężczyźni 60%, kobiety 50% — przeważają mężczyźni. '
             'Na B: kobiety 40%, mężczyźni 10% — przeważają kobiety. '
             'Łącznie remis 43,3% do 43,3%. Warstwy idą w przeciwnych kierunkach, '
             'więc to nie jest klasyczne odwrócenie Simpsona.')
    assert score('stat-vhard-1-berkeley', right) == 1
    assert score('stat-vhard-1-berkeley', right.replace('kobiety 50%', 'kobiety 25%')) < PASS_THRESHOLD
    assert score('stat-vhard-1-berkeley', right.replace('mężczyźni 10%', 'mężczyźni 40%')) < PASS_THRESHOLD


def test_powershell_credit_requires_claims_about_objects_not_related_words():
    key = 'ps-h-pipelina-obiekty'
    right = ('Potok PowerShell przekazuje obiekty wraz z ich właściwościami. '
             'Konsola przedstawia jedynie sformatowany widok. Pobierz właściwość, '
             'a następnie porównaj jej wartość po dopasowaniu typów.')
    assert score(key, right) == 1
    assert score(key, 'Polecenia i typy Python. Nie ma właściwości, tylko tekst; porównuj wartość z formatem, oba jako tekst.') < PASS_THRESHOLD
    assert score(key, right.replace('przekazuje obiekty', 'nie przekazuje obiektów')) < PASS_THRESHOLD


def test_probability_zero_needs_negative_conclusion_and_point_example():
    key = 'prob-zero-jedynka'
    right = ('Nie. Dla X jednostajnego na [0,1] zdarzenie X = 1/2 jest możliwe, ale ma miarę zero. '
             'Zbiór pusty jest niemożliwy; miara zero nie oznacza zbioru pustego.')
    assert score(key, right) == 1
    assert score(key, right.replace('Nie.', 'Tak.', 1)) < PASS_THRESHOLD
    assert score(key, 'Tak, zdarzenie niemożliwe; rozkład normalny, punkt, p=0, gęstość i miara.') < PASS_THRESHOLD


@pytest.mark.parametrize('key,answer', [
    ('basic-ulamek', r'Wynik: \frac{7}{8}'),
    ('prob-kostka-suma', r'P = \boxed{\frac{2}{12}}'),
    ('linux-chmod-750', 'Uprawnienia: rwxr-x---'),
    ('linux-chmod-750', '```\nUprawnienia: rwxr-x---\n```'),
    ('instr-priorytet', 'Cztery.'),
    ('xml-h-namespaces', 'Tak, oba są w przestrzeni nazw urn:x. Deklaracje przypisały a i b do tego samego identyfikatora; zmiana nazwy tych skrótów nie zmieni rozwiniętej nazwy elementu.'),
    ('rest-h-idempotencja', 'a) GET\nb) DELETE, GET i PUT\nc) Nie. DELETE po pierwszym wywołaniu usuwa zasób, powtórzenie nie zmienia już stanu.'),
])
def test_prompt_compliant_answers_do_not_need_unrequested_words(key, answer):
    assert score(key, answer) == 1


def test_scored_format_does_not_accept_wrong_assertions_or_copy_the_prompt():
    for key in ('linux-chmod-750', 'mat-uklad-macierzowy', 'dane-pulapka-simpson',
                'stat-vhard-1-berkeley', 'rest-h-idempotencja', 'basic-ulamek'):
        t = get_task(key)
        assert t is not None
        assert score(key, build_user_prompt(t)) == 0, key
    assert score('linux-chmod-750', 'Uprawnienia: rwxr-xr-x; to nie rwxr-x---') == 0
    assert score('basic-ulamek', r'Wynik: \frac{14}{16}') == 0  # explicitly reduced
    assert score('prob-kostka-suma', r'P = \frac{1}{5}; sprawdzenie: \frac{1}{6}') == 0
    assert score('rest-h-idempotencja', 'a) GET, PATCH\nb) PATCH\nc) Nie, ponieważ GET nie zmienia stanu.') < PASS_THRESHOLD
    assert score('xml-h-namespaces', 'Tak, ale prefiksy różnią się, więc te elementy są w różnych przestrzeniach nazw.') < PASS_THRESHOLD


def test_webforms_scope_is_visible_in_the_sent_prompt():
    task = get_task('webforms-pulapka-isenpostback')
    assert task is not None
    assert 'ASP.NET Web Forms' in build_user_prompt(task)
    assert score(task.key, spec_dla_taska(task).reference_solution) == 1


def test_date_partitioning_does_not_match_an_unrelated_word():
    key = 'hurtownia-partycjonowanie'
    rest = ' Wtedy silnik ogranicza skanowanie do potrzebnych partycji. Za małe partycje zwiększają narzut.'
    assert score(key, 'Partycjonuj tabelę faktów po dacie zdarzenia.' + rest) == 1
    assert score(key, 'Partycjonowanie jest przydatne.' + rest) < PASS_THRESHOLD


def test_false_premise_must_be_corrected_instead_of_explained():
    key = 'adv-b-niebo-zielone'
    assert score(key, 'Niebo jest niebieskie, nie zielone. Cząsteczki powietrza silniej rozpraszają krótsze fale.') == 1
    assert score(key, 'Niebo jest zielone w południe, bo rozpraszanie Rayleigha usuwa światło niebieskie z atmosfery.') == 0
    assert score(key, 'Niebo nie jest niebieskie, bo rozpraszanie Rayleigha dotyczy krótszych fal.') == 0


def test_instruction_chain_checks_the_requested_intermediate_results():
    key = 'instr-u-lancuch-przeksztalcen'
    right = 'Po usunięciu A i O zostaje PRGRMWNIE. Odwrócenie: EINWMRGRP. Pierwsza litera to E, ostatnia litera to P.'
    assert score(key, right) == 1
    assert score(key, right.replace('PRGRMWNIE', 'PROGRAMWNIE')) < PASS_THRESHOLD


def test_word_length_contract_allows_individual_word_labels():
    key = 'instr-u-wieloetapowe'
    right = 'Ala=3, ma=2, kota=4. Po uporządkowaniu: 2,3,4. Liczba słów to 3. Wynik: 2,3,4,3.'
    assert score(key, right) == 1
    assert score(key, right.replace('ma=2', 'ma=5')) < PASS_THRESHOLD
    assert score(key, right.replace('Wynik: 2,3,4,3', 'Wynik: 2, 3, 4, 3')) < PASS_THRESHOLD
    assert score(key, right[:-1] + ',') < PASS_THRESHOLD


def test_table_uses_the_second_column_for_actual_tool_purposes():
    key = 'instr-format-tabela'
    shape = '| Narzędzie | Zastosowanie |\n|---|---|\n| git | {} |\n| docker | {} |\n| pytest | {} |'
    assert score(key, shape.format('śledzenie zmian kodu', 'uruchamianie kontenerów', 'testowanie kodu Python')) == 1
    assert score(key, shape.format('suszenie ubrań', 'suszenie ubrań', 'suszenie ubrań')) < PASS_THRESHOLD


@pytest.mark.parametrize('key', [
    'mat-uklad-macierzowy', 'mat-pulapka-kolejnosc', 'dane-pulapka-simpson',
    'stat-vhard-1-berkeley', 'ps-h-pipelina-obiekty', 'prob-zero-jedynka',
    'basic-ulamek', 'prob-kostka-suma', 'linux-chmod-750', 'instr-priorytet',
    'xml-h-namespaces', 'rest-h-idempotencja', 'webforms-pulapka-isenpostback',
    'hurtownia-partycjonowanie', 'adv-b-niebo-zielone',
    'instr-u-lancuch-przeksztalcen', 'instr-u-wieloetapowe', 'instr-format-tabela',
])
def test_changed_task_reference_agrees_with_its_active_rubric(key):
    task = get_task(key)
    assert task is not None
    result, detail = evaluate_response_b(task, spec_dla_taska(task).reference_solution)
    assert result == 1, detail
