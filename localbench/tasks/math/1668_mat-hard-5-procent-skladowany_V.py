# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-hard-5-procent-skladowany
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""mat-hard-5-procent-skladowany — Matematyka: procent składany i logarytm (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-hard-5-procent-skladowany", domain="matematyka", level=5,
             title="Matematyka: procent składany i logarytm (bardzo trudne)",
             prompt=("Lokata 5000 zł na 8% rocznie, kapitalizacja roczna. Po ilu PEŁNYCH latach "
                     "saldo przekroczy 7500 zł? Podaj liczbę lat (całkowitą)."),
             max_tokens=450,
             evaluator=number_is(6.0, tol=0.01),
             expect="Po 6 latach. 5000 × 1,08^5 = 7346,64 (za mało), 5000 × 1,08^6 = 7934,37 "
                    "(przekracza 7500). Logarytm: ln(1,5)/ln(1,08) ≈ 5,27 → trzeba 6 PEŁNYCH "
                    "lat. Wynik 6 NIE występuje w treści — żadna podana liczba nim nie jest.",
             solution="Warunek: 5000 × 1,08^n > 7500, czyli 1,08^n > 1,5. n > ln(1,5)/ln(1,08) ≈ 5,27. "
                      "Po 5 latach 7346,64 zł (za mało), po 6 latach 7934,37 zł. Odpowiedź: 6 lat.")
]


def fill() -> None:
    register(_T)
