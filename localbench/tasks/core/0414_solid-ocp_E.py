"""solid-ocp — SOLID: OCP — rozszerzanie bez modyfikacji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(
        key="solid-ocp", domain="programowanie", difficulty=2, lang="pl",
        title="SOLID: OCP — rozszerzanie bez modyfikacji",
        prompt=(
            "Funkcja `def discount(customer_type):` ma rosnącą liczbę `if/elif` dla typów klientów. "
            "Zaproponuj rozwiązanie zgodne z OCP (open/closed) i podaj kod Pythona (maks. 20 linii) "
            "z rejestrem strategii. Zwróć kod w ```python."
        ),
        max_tokens=1250, kind="code",
        test_code="""
def _test():
    register = STRATEGIES if 'STRATEGIES' in globals() else None
    assert 'discount_for' in globals(), 'brak funkcji discount_for'
    r1 = discount_for('regular', 100)
    r2 = discount_for('vip', 100)
    assert r1 == 100, r1
    assert r2 == 90, r2
    # dodanie nowej strategii nie może wymagać zmiany discount_for
    try:
        add_strategy('student', lambda amount: amount * 0.8)
    except NameError:
        pass
    else:
        assert discount_for('student', 100) == 80.0
    print('PASS')

_test()
""",
        solution="""
STRATEGIES = {}

def add_strategy(name, fn):
    STRATEGIES[name] = fn

def discount_for(customer_type, amount):
    fn = STRATEGIES.get(customer_type, lambda a: a)
    return fn(amount)

add_strategy('vip', lambda amount: amount * 0.9)
""",
        expect="rejestr strategii + discount_for",
    )
]


def fill() -> None:
    register(_T)
