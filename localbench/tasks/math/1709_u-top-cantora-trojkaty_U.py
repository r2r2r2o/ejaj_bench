# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-cantora-trojkaty
# verifier_kind=consistency
# execution_requirement=none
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""u-top-cantora-trojkaty — Matematyka: trójkąty pitagorejskie o obwodzie < 1000

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-cantora-trojkaty", domain="matematyka", level=6,
             title="Matematyka: trójkąty pitagorejskie o obwodzie < 1000",
             prompt=(
                 "Ile jest trójkątów prostokątnych o bokach całkowitych i obwodzie MNIEJSZYM "
                 "niż 1000? Format: `Trójkątów: <liczba>`"
             ),
             max_tokens=900,
             evaluator=number_is(324),
             expect="324. Liczymy wszystkie trójki (a, b, c) z a² + b² = c², a ≤ b, a + b + c < 1000. "
                    "Uwaga na off-by-one: obwód DOKŁADNIE 1000 (np. 200-375-425) nie wchodzi.",
             solution="Trójkątów: 324")
]


def fill() -> None:
    register(_T)
