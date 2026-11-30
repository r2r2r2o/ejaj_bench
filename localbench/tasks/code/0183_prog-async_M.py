# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=prog-async
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""prog-async — Współbieżność: async vs wątki

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-async", domain="programowanie", level=3, lang="pl",
        title="Współbieżność: async vs wątki",
        prompt=(
            "Czym różni się model async/await od wątków? W jakim przypadku async jest lepszy, a kiedy gorszy? "
            "Maksymalnie 4 zdania, konkretnie."
        ),
        max_tokens=350,
        evaluator=any_group([["i/o", "sieci", "dysk", "blokuj", "blokując"], ["goryl", "cpu", "oblicze", "wątk", "watk", "proces"]]),
        expect="async dla I/O, wątki/procesy dla CPU-bound",
    )
]


def fill() -> None:
    register(_T)
