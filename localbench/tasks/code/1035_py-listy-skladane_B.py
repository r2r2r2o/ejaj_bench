# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=py-listy-skladane
# verifier_kind=exec
# execution_requirement=always
# capability_group=kod_python_dane
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""py-listy-skladane — Python: list comprehension (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="py-listy-skladane", domain="python", kind="code", level=1,
             title="Python: list comprehension (banalne)",
             prompt=("Napisz funkcję `kwadraty(n)`, która zwraca listę kwadratów liczb 1..n. "
                     "Dla n=4 wynik to `[1, 4, 9, 16]`. Zwróć kod w ```python."),
             max_tokens=300,
             test_code='''assert kwadraty(4) == [1, 4, 9, 16], kwadraty(4)
assert kwadraty(1) == [1]
assert kwadraty(0) == []
# karta 212: wzór dla dowolnego n i lista liczb całkowitych
assert kwadraty(7) == [1, 4, 9, 16, 25, 36, 49], kwadraty(7)
wynik = kwadraty(12)
assert len(wynik) == 12 and wynik[-1] == 144, wynik
assert all(type(x) is int for x in wynik), wynik
print("PASS")''',
             solution='''def kwadraty(n):
    return [i * i for i in range(1, n + 1)]''',
             expect="""def kwadraty(n):
    return [i * i for i in range(1, n + 1)]""",)
]


def fill() -> None:
    register(_T)
