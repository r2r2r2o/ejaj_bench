# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-lru
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""kod-lru — Cache LRU

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-lru", domain="kod", level=3, lang="pl",
        title="Cache LRU",
        prompt=(
            "Napisz klasę `LRUCache(capacity)` z metodami `get(key)` (zwraca -1 gdy brak) i `put(key, value)`. "
            "Po przekroczeniu pojemności usuń najdawniej używany element.\n" + PY_ONLY
        ),
        # 2100 nie starczylo: w przebiegu 20261111-214702 model zuzywal 1200
        # tokenow i urwal kod w polowie `put()` (implementacja liste na wezlach).
        # Prompt zabrania wyjasnien, wiec caly budzet idzie na kod — 2400 to sufit.
        max_tokens=2400, kind="code",
        python_require_single_block=True,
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
    c3 = LRUCache(2)
    c3.put('first', 10); c3.put('second', 20)
    c3.put('first', 30); c3.put('third', 40)
    assert c3.get('second') == -1 and c3.get('first') == 30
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
        expect="""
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
    )
]


def fill() -> None:
    register(_T)
