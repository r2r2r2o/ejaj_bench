# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-ortografia
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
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
"""pl-ortografia — Ortografia: uzupełnij luki (ó/u, rz/ż, ch/h)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import contains_all, Task, register

_T: list[Task] = [
    Task(
        key="pl-ortografia", domain="polski", level=1,
        title="Ortografia: uzupełnij luki (ó/u, rz/ż, ch/h)",
        prompt=(
            "Uzupełnij brakujące litery w wyrazach, podając CAŁE wyrazy w jednej linii, oddzielone przecinkami:\n"
            "1) k_ń, 2) ma_ż, 3) hała_, 4) ż_łw, 5) wie_ż"
        ),
        max_tokens=150,
        evaluator=contains_all(["koń", "mąż", "hałas", "żółw", "wieża"]),
        expect="koń, mąż, hałas, żółw, wieża",
    )
]


def fill() -> None:
    register(_T)
