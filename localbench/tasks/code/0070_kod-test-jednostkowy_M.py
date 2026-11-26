"""kod-test-jednostkowy — Napisanie testów jednostkowych

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="kod-test-jednostkowy", domain="kod", difficulty=3, lang="pl",
        title="Napisanie testów jednostkowych",
        prompt=(
            "Masz funkcję `discount(price, is_member)` zwracającą cenę po rabacie: 10% dla każdego, "
            "dodatkowe 5% (łącznie) dla członka; cena nie może być ujemna, a dla `price <= 0` ma być ValueError. "
            "Napisz testy pytest (co najmniej 4), które wykryją typowe błędy implementacji. "
            "Zwróć tylko kod w ```python."
        ),
        max_tokens=900, kind="code",
        test_code="""
def _reference(price, is_member):
    if price <= 0:
        raise ValueError('price must be positive')
    rate = 0.15 if is_member else 0.10
    return price * (1 - rate)

def _run_tests_on(impl, tests):
    _rpc_bind_function('discount', impl)
    for test in tests:
        test()

def _test():
    # Rodzic wywołuje funkcje testowe przez proxy; kod odpowiedzi uruchamia
    # wyłącznie dziecko. Wynik i licznik należą do rodzica.
    tests = [test for name, test in globals().items() if name.startswith('test_') and callable(test)]
    assert len(tests) >= 4, f'oczekiwano >=4 testów, jest {len(tests)}'
    _run_tests_on(_reference, tests)
    # testy musza wywrocic sie na zepsutej implementacji:
    def broken_1(price, is_member):
        return price  # brak rabatu
    def broken_2(price, is_member):
        if price <= 0:
            raise ValueError()
        return price * 0.9  # błąd: członek dostaje tylko 10% rabatu
    caught = 0
    for broken in (broken_1, broken_2):
        try:
            _run_tests_on(broken, tests)
        except (AssertionError, ValueError):
            caught += 1
        except Exception as exc:
            # pytest.raises zgłasza Failed, kiedy oczekiwany wyjątek nie wystąpił.
            # Błąd protokołu lub przerwanie procesu nie jest wykryciem mutacji.
            if type(exc).__name__ != 'Failed':
                raise
            caught += 1
    assert caught >= 1, 'testy nie wykrywają zepsutej implementacji'
    print('PASS')

_test()
""",
        solution="""
import pytest

def test_zwykla_cena():
    assert discount(100, False) == pytest.approx(90.0)

def test_czlonek():
    assert discount(100, True) == pytest.approx(85.0)

def test_ujemna_cena():
    with pytest.raises(ValueError):
        discount(-5, False)

def test_zero():
    with pytest.raises(ValueError):
        discount(0, True)

def test_zaokraglenie():
    assert discount(19.99, False) == pytest.approx(17.991, rel=1e-6)
""",
        expect="≥4 testy wykrywające błędy",
    )
]


def fill() -> None:
    register(_T)
