# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-dekorator-czas
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""py-dekorator-czas — Python: dekorator

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-dekorator-czas", domain="python", kind="code", level=3,
             title="Python: dekorator",
             prompt=("Napisz dekorator `licz_wywolania`, który zlicza wywołania funkcji i udostępnia "
                     "licznik jako atrybut `f.wywolania`. Zwróć kod w ```python."),
             max_tokens=450,
             test_code='''from functools import wraps

@licz_wywolania
def f(x):
    return x * 2

f(1); f(2); f(3)
assert f.wywolania == 3, f.wywolania
assert f(4) == 8
assert f.wywolania == 4

# karta 202: licznik od zera przed pierwszym wywołaniem, osobny dla każdej funkcji,
# dowolne argumenty pozycyjne i nazwane
@licz_wywolania
def g(a, b, c):
    return a + b + c

assert g.wywolania == 0, g.wywolania
assert g(1, 2, c=3) == 6
assert g(1, b=1, c=0) == 2
assert g.wywolania == 2, g.wywolania
assert f.wywolania == 4, f.wywolania
print("PASS")''',
             solution='''from functools import wraps


def licz_wywolania(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.wywolania += 1
        return func(*args, **kwargs)
    wrapper.wywolania = 0
    return wrapper''',
             expect="""from functools import wraps


def licz_wywolania(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.wywolania += 1
        return func(*args, **kwargs)
    wrapper.wywolania = 0
    return wrapper""",)
]


def fill() -> None:
    register(_T)
