# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=kod-kafelki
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
"""kod-kafelki — Programowanie dynamiczne: minimalne koszty

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-kafelki", domain="kod", level=3, lang="pl",
        title="Programowanie dynamiczne: minimalne koszty",
        prompt=(
            "Masz listę kosztów `costs`, gdzie `costs[i]` to koszt wejścia na stopień i. Możesz wejść "
            "na stopień 0 lub 1, potem na i+1 lub i+2. Koszt dotarcia na szczyt = suma kosztów odwiedzonych stopni. "
            "Napisz `min_cost(costs)` zwracające minimalny koszt dotarcia na szczyt.\n" + PY_ONLY
        ),
        max_tokens=900, kind="code",
        test_code="""
def _test():
    assert min_cost([10, 15, 20]) == 15, min_cost([10, 15, 20])
    assert min_cost([1, 100, 1, 1, 1, 100, 1, 1, 100, 1]) == 6, min_cost([1, 100, 1, 1, 1, 100, 1, 1, 100, 1])
    assert min_cost([0, 0]) == 0
    # Asymetryczne: start z 1, ostatni skok z n-2, pojedyncze kroki w środku.
    assert min_cost([7, 1, 1, 9, 1]) == 3, min_cost([7, 1, 1, 9, 1])
    assert min_cost([1, 5, 5, 1, 50, 1]) == 7, min_cost([1, 5, 5, 1, 50, 1])
    assert min_cost([3, 2, 4, 1, 8, 2, 2]) == 5, min_cost([3, 2, 4, 1, 8, 2, 2])
    print('PASS')

_test()
""",
        solution="""
def min_cost(costs):
    n = len(costs)
    if n <= 2:
        return min(costs) if costs else 0
    a, b = costs[0], costs[1]
    for i in range(2, n):
        a, b = b, costs[i] + min(a, b)
    return min(a, b)
""",
        expect="""
def min_cost(costs):
    n = len(costs)
    if n <= 2:
        return min(costs) if costs else 0
    a, b = costs[0], costs[1]
    for i in range(2, n):
        a, b = b, costs[i] + min(a, b)
    return min(a, b)
""",
    )
]


def fill() -> None:
    register(_T)
