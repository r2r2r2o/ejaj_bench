# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-topk-kod
# verifier_kind=exec
# execution_requirement=always
# capability_group=algorytmy_struktury_krypto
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
"""ds-topk-kod — Struktury: k największych elementów (kopiec)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="ds-topk-kod", domain="struktury_danych", level=2, lang="pl",
         title="Struktury: k największych elementów (kopiec)",
         prompt=("Napisz `top_k(xs, k)`, która zwraca k największych elementów malejąco (użyj heapq). "
                 "Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert top_k([5, 1, 9, 3, 7], 2) == [9, 7]
    assert top_k([1, 2], 5) == [2, 1]
    assert top_k([], 3) == []
    assert top_k([4, 4, 2], 2) == [4, 4]
    assert top_k([8, 1, 4], 0) == []
    assert top_k([-5, -1, -3, -1], 3) == [-1, -1, -3]
    assert top_k([2, -3, 5], 3) == [5, 2, -3]
    assert top_k([2, -3, 5], 1) == [5]
    assert top_k([0, 3, 1, 2, 2, 3], 3) == [3, 3, 2]
    print('PASS')

_test()
""",
         solution="""
import heapq


def top_k(xs, k):
    if k <= 0:
        return []
    return heapq.nlargest(k, xs)
""",
         expect="""
import heapq


def top_k(xs, k):
    if k <= 0:
        return []
    return heapq.nlargest(k, xs)
""",)
]


def fill() -> None:
    register(_T)
