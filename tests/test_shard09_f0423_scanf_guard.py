"""Regresja F0423: strażnik ze zwrotem wystarcza bez inicjalizacji.

Odczyt zdominowany udanym przypisaniem nie wymaga zerowania — init to pas
bezpieczeństwa. Grader akceptuje strażnik albo inicjalizację.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-v-scanf-i-niezainicjalizowana-zmienna'
GUARD = ('scanf zwraca liczbę wczytanych pól; przy tekście zwraca 0 zamiast jeden. '
         'Wtedy n jest niezainicjalizowana i wypisuje śmieci ze stosu — niezdefiniowane zachowanie, '
         'optymalizator może wypisać zero. Poprawka: strażnik — jeśli wynik to nie 1, zwróć błąd '
         'i wcześniej zakończ, nie czytaj zmiennej.')

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or '')[0] == 1.0
    assert 'oba konieczne' not in (t.solution or '')

def test_guard_without_init_full_credit():
    assert _evaluate(get_task(KEY), GUARD)[0] == 1.0
