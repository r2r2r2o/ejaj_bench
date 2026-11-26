"""test_1729_guard_without_init_full_credit — wyodrębnione z tests/test_shard09_f0423_scanf_guard.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'c-v-scanf-i-niezainicjalizowana-zmienna'


GUARD = ('scanf zwraca liczbę wczytanych pól; przy tekście zwraca 0 zamiast jeden. '
         'Wtedy n jest niezainicjalizowana i wypisuje śmieci ze stosu — niezdefiniowane zachowanie, '
         'optymalizator może wypisać zero. Poprawka: strażnik — jeśli wynik to nie 1, zwróć błąd '
         'i wcześniej zakończ, nie czytaj zmiennej.')


def test_guard_without_init_full_credit():
    assert _evaluate(get_task(KEY), GUARD)[0] == 1.0

