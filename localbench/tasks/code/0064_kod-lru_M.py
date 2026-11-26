"""kod-lru — Cache LRU

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-lru", domain="kod", difficulty=3, lang="pl",
        title="Cache LRU",
        prompt=(
            "Napisz klasę `LRUCache(capacity)` z metodami `get(key)` (zwraca -1 gdy brak) i `put(key, value)`. "
            "Po przekroczeniu pojemności usuń najdawniej używany element.\n" + PY_ONLY
        ),
        # 2100 nie starczylo: w przebiegu 20261111-214702 model zuzywal 1200
        # tokenow i urwal kod w polowie `put()` (implementacja liste na wezlach).
        # Prompt zabrania wyjasnien, wiec caly budzet idzie na kod — 2400 to sufit.
        max_tokens=2400, kind="code",
        test_code="""
def _test():
    c = LRUCache(2)
    c.put(1, 1); c.put(2, 2)
    assert c.get(1) == 1
    c.put(3, 3)                 # usunie 2
    assert c.get(2) == -1
    assert c.get(3) == 3
    c.put(4, 4)                 # usunie 1
    assert c.get(1) == -1
    c2 = LRUCache(1); c2.put(1, 1); assert c2.get(1) == 1
    print('PASS')

_test()
""",
        solution="""
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        if key in self.data:
            self.data.move_to_end(key)
        self.data[key] = value
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)
""",
        expect="LRU semantics",
    )
]


def fill() -> None:
    register(_T)
