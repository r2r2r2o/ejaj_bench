# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-off-by-one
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
"""edge-off-by-one — Debug: off-by-one

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="edge-off-by-one", domain="kod", level=2, lang="pl", tags=["edge"],
         title="Debug: off-by-one",
         prompt=("Funkcja ma zwracać ostatnie `n` elementów listy. Co jest źle i jaka jest poprawka?\n\n"
                 "```python\ndef last_n(xs, n):\n    return xs[len(xs) - n - 1:]\n```\n\n"
                 "Podaj poprawioną wersję kodu w ```python (musi działać dla n=0 i n > len(xs))."),
         max_tokens=450, kind="code",
         test_code="""
def _test():
    assert last_n([1,2,3,4], 2) == [3,4]
    assert last_n([1,2,3], 0) == [], last_n([1,2,3], 0)
    assert last_n([1,2], 5) == [1,2]
    assert last_n(['a', 'b', 'c'], 4) == ['a', 'b', 'c']
    assert last_n(['x', 'x', 'y'], 3) == ['x', 'x', 'y']
    assert last_n([], 1) == []
    print('PASS')

_test()
""",
         solution="""def last_n(xs, n):
    if n <= 0:
        return []
    return xs[-n:]


def last_n2(xs, n):
    if n <= 0:
        return []
    return xs[max(len(xs) - n, 0):]
""",
         expect="""def last_n(xs, n):
    if n <= 0:
        return []
    return xs[-n:]


def last_n2(xs, n):
    if n <= 0:
        return []
    return xs[max(len(xs) - n, 0):]
""",)
]


def fill() -> None:
    register(_T)
