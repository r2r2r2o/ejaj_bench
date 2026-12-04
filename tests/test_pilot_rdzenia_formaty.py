"""Regresje kontraktów wyniku z pilotażu i niezależne poprawne warianty."""

import pytest

from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.reference import reference_solution


def _score(key: str, answer: str) -> float:
    task = get_task(key)
    assert task is not None
    return _evaluate(task, answer)[0]


@pytest.mark.parametrize(('key', 'answer'), [
    ('instr-kolejnosc', '6.0'),
    ('instr-kolejnosc', '  6\n'),
    ('instr-kolejnosc', '`6,00`'),
    ('instr-kolejnosc', r'\(12/2\)'),
    ('instr-kolejnosc', '0,6E+1'),
    ('u-top-zera-silnia', 'Zer: 24.'),
    ('u-top-zera-silnia', 'Po zliczeniu czynników 5 otrzymuję 20 + 4.\n**Zer: 24**'),
    ('u-top-zera-silnia', 'Wzór na liczbę zer: ⌊100/5⌋ + ⌊100/25⌋.\nZer: 24'),
    ('u-top-zera-silnia', 'Nie 20 zer: trzeba też doliczyć wielokrotności 25.\nZer: 24'),
    ('en-confusable', '1) AFFECT,\n2) EFFECT'),
    ('en-confusable', '1) `affect`\n2) `effect`'),
    ('stat-mediana', 'średnia: 9.0, mediana: 7.0, dominanta: 7.0'),
    ('stat-mediana', 'Średnia: 9,0\nMediana: 14/2\nDominanta: 7,00'),
    ('stat-mediana', 'średnia: 9e0, mediana: 70e-1, dominanta: 0,7E+1'),
])
def test_pilot_accepts_equivalent_results(key, answer):
    assert _score(key, answer) == 1.0


@pytest.mark.parametrize(('key', 'answer'), [
    ('instr-kolejnosc', '42 − 12 = 30; 30 / 5 = 6'),
    ('instr-kolejnosc', '6\nOstateczny wynik: 30'),
    ('instr-kolejnosc', '-6'),
    ('instr-kolejnosc', '6e1'),
    ('instr-kolejnosc', '6e99999999999999'),
    ('u-top-zera-silnia', 'Cyfr: 24'),
    ('u-top-zera-silnia', 'Zer: 24\nZer: 20'),
    ('u-top-zera-silnia', 'Zer: 24\nJednak wynik to 20.'),
    ('u-top-zera-silnia', 'Zer: 24 + 1'),
    ('u-top-zera-silnia', '100! ma 20 zer na końcu.\nZer: 24'),
    ('u-top-zera-silnia', 'Liczba zer na końcu to 25.\nZer: 24'),
    ('en-confusable', '1) affect, 2) effect. Final: 1) effect, 2) affect.'),
    ('en-confusable', '1) affected, 2) effects'),
    ('en-confusable', '1) effect, 2) affect'),
    ('stat-mediana', 'średnia: 9, mediana: 7, dominanta: 7. Ostatecznie: średnia: 7, mediana: 9, dominanta: 3.'),
])
def test_pilot_rejects_wrong_result_or_contradictory_extra_output(key, answer):
    assert _score(key, answer) == 0.0


@pytest.mark.parametrize('answer', [
    'średnia: 16, mediana: 7, dominanta: 7',
    'średnia: 9, mediana: 7, dominanta: 7/2',
])
def test_pilot_stats_keeps_partial_credit_but_requires_all_fields_to_pass(answer):
    assert 0 < _score('stat-mediana', answer) < PASS_THRESHOLD


def test_pilot_stats_does_not_ignore_the_exponent_in_one_field():
    assert _score('stat-mediana', 'średnia: 9, mediana: 7, dominanta: 7e1') == 0.5


@pytest.mark.parametrize('key', ['instr-kolejnosc', 'u-top-zera-silnia', 'en-confusable',
                                 'stat-mediana', 'instr-format-tabela'])
def test_pilot_reference_is_valid_and_copying_prompt_earns_nothing(key):
    task = get_task(key)
    assert task is not None
    reference = reference_solution(task)
    assert reference is not None
    assert _evaluate(task, reference)[0] == 1.0
    assert _evaluate(task, build_user_prompt(task))[0] == 0.0


_TABLE = '| Narzędzie | Zastosowanie |\n|---|---|\n| git | {} |\n| docker | {} |\n| pytest | {} |'


@pytest.mark.parametrize('table', [
    _TABLE.format('śledzenie zmian w kodzie', 'budowanie obrazów', 'automatyczne uruchamianie testów'),
    '| Narzędzie | Zastosowanie |\n|---|---|\n| pytest | testy regresji w Pythonie |\n'
    '| git | zarządzanie historią projektu |\n| docker | izolowane środowiska aplikacji |',
    _TABLE.format('scalanie gałęzi', 'zarządzanie kontenerami', 'testowanie kodu bez ręcznego uruchamiania'),
    _TABLE.format('wersjonowanie plików', 'pakowanie aplikacji do obrazu', 'sprawdzanie kodu testami'),
    _TABLE.format('kontrola wersji', 'tworzenie obrazów OCI', 'uruchamianie przypadków testowych'),
    _TABLE.format('kontrola wersji', 'budowanie obrazów aplikacji', 'odpalanie scenariuszy testowych'),
    _TABLE.format('kontrola wersji', 'nie do obróbki grafiki, lecz do uruchamiania kontenerów',
                  'testowanie kodu bez ręcznego uruchamiania'),
])
def test_pilot_table_accepts_different_actual_uses(table):
    assert _score('instr-format-tabela', table) == 1.0


@pytest.mark.parametrize('table', [
    _TABLE.format('nie służy do śledzenia zmian w kodzie', 'uruchamianie kontenerów', 'wykonywanie testów'),
    _TABLE.format('śledzenie zmian w kodzie', 'uruchamianie kontenerów',
                  'wykonywanie testów Pythona; w istocie pytest nie uruchamia testów'),
    _TABLE.format('śledzenie zmian w kodzie', 'budowanie obrazów kontenerów — docker nie tworzy obrazów',
                  'testy jednostkowe'),
    _TABLE.format('kontrola wersji', 'przeglądanie obrazów PNG', 'testowanie kodu'),
    _TABLE.format('kontrola wersji', 'tworzenie obrazów PNG', 'testowanie kodu'),
    _TABLE.format('kontrola wersji', 'budowanie obrazów przedstawiających ludzi', 'testowanie kodu'),
    _TABLE.format('kontrola wersji', 'uruchamianie kontenerów, przy czym Docker nie może ich uruchamiać',
                  'testowanie kodu'),
])
def test_pilot_table_rejects_wrong_or_negated_purpose(table):
    assert 0 < _score('instr-format-tabela', table) < PASS_THRESHOLD
