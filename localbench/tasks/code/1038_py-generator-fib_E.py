# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-generator-fib
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""py-generator-fib — Python: generator

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import itertools

_T: list[Task] = [
    Task(key="py-generator-fib", domain="python", kind="code", level=2,
             title="Python: generator",
             prompt=("Napisz generator `fib()`, który nieskończenie zwraca kolejne liczby Fibonacciego "
                     "zaczynając od 0, 1, 1, 2, ... Użyj `yield`. Zwróć kod w ```python."),
             max_tokens=400,
             # F0413: sama 8-elementowa próbka przepuszczała skończoną listę.
             # isinstance() odpada — przez RPC rodzic widzi proxy, nie generator;
             # interfejs iteratora sprawdza next(), a wytrwałość dłuższy prefiks.
             test_code='''import itertools
# interfejs iteratora: zwrócona lista nie ma next() i sypie się tutaj
assert next(fib()) == 0
assert list(itertools.islice(fib(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]
# 20 próbek nie dowodzi nieskończoności — sprawdza dłuższy prefiks
assert list(itertools.islice(fib(), 20)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181]
first = fib()
prefix = list(itertools.islice(first, 100))
assert len(prefix) == 100 and prefix[:2] == [0, 1]
assert all(c == a + b for a, b, c in zip(prefix, prefix[1:], prefix[2:]))
second = fib()
assert next(second) == 0
assert next(first) == prefix[-2] + prefix[-1]
assert next(second) == 1
print("PASS")''',
             solution='''def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b''',
             expect="""def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b""",)
]


def fill() -> None:
    register(_T)
