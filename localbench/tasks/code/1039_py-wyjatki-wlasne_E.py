"""py-wyjatki-wlasne — Python: własny wyjątek

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-wyjatki-wlasne", domain="python", kind="code", difficulty=2,
             title="Python: własny wyjątek",
             prompt=("Zdefiniuj wyjątek `ZaMalo(ValueError)` i funkcję `sprawdz(x)`, która rzuca go, "
                     "gdy x < 10, a dla x >= 10 zwraca `'ok'`. Zwróć kod w ```python."),
             max_tokens=400,
             test_code='''assert sprawdz(10) == 'ok'
assert sprawdz(99) == 'ok'
try:
    sprawdz(3)
except ZaMalo:
    pass
else:
    raise AssertionError("nie podniesiono wyjątku")
assert issubclass(ZaMalo, ValueError)
print("PASS")''',
             solution='''class ZaMalo(ValueError):
    pass


def sprawdz(x):
    if x < 10:
        raise ZaMalo(f"za malo: {x}")
    return "ok"''')
]


def fill() -> None:
    register(_T)
