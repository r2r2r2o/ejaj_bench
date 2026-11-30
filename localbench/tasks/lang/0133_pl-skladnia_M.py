# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-skladnia
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""pl-skladnia — Analiza składniowa

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import contains_all, Task, register

_T: list[Task] = [
    Task(
        key="pl-skladnia", domain="polski", level=3,
        title="Analiza składniowa",
        prompt=(
            "W zdaniu: 'Wczoraj wieczorem dziewczynka podarowała koleżance książkę.' wskaż podmiot, "
            "orzeczenie i dopełnienia. Format: `Podmiot: ..., Orzeczenie: ..., Dopełnienia: ...`."
        ),
        max_tokens=300,
        evaluator=contains_all(["dziewczynka", "podarowała", "koleżance", "książkę"]),
        expect="dziewczynka / podarowała / koleżance, książkę",
    )
]


def fill() -> None:
    register(_T)
