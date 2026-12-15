# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-kod-skalarny
# verifier_kind=exec
# execution_requirement=always
# capability_group=matematyka_statystyka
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
"""vec-kod-skalarny — Wektory: iloczyn skalarny (kod, banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="vec-kod-skalarny", domain="wektory", level=1, lang="pl",
         title="Wektory: iloczyn skalarny (kod, banalne)",
         prompt=("Napisz `dot(a, b)`, która zwraca iloczyn skalarny dwóch wektorów (list liczb) i rzuca "
                 "`ValueError`, gdy długości się różnią. Zwróć kod w ```python."),
         max_tokens=700, kind="code",
         test_code="""
def _test():
    assert dot([1, 2, 3], [4, 5, 6]) == 32
    assert dot([], []) == 0
    # karta 217: liczby niecałkowite i ujemne, wynik bez zaokrągleń i bez wartości bezwzględnej
    assert abs(dot([0.5, -1.5], [3, 2]) - (-1.5)) < 1e-9, dot([0.5, -1.5], [3, 2])
    assert dot([-2, 3], [4, 1]) == -5
    try:
        dot([1, 2], [1])
    except ValueError:
        pass
    else:
        raise AssertionError('brak ValueError')
    for a, b in [([1], [1, 2]), ([], [1]), ([1], [])]:
        try:
            dot(a, b)
        except ValueError:
            pass
        else:
            raise AssertionError('brak ValueError dla nierównych długości')
    print('PASS')

_test()
""",
         solution="""
def dot(a, b):
    if len(a) != len(b):
        raise ValueError('różne długości')
    return sum(x * y for x, y in zip(a, b))
""",
         expect="""
def dot(a, b):
    if len(a) != len(b):
        raise ValueError('różne długości')
    return sum(x * y for x, y in zip(a, b))
""",)
]


def fill() -> None:
    register(_T)
