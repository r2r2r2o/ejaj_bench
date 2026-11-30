# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-antonimy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""pl-antonimy — Antonimy

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-antonimy", domain="polski", level=1,
        title="Antonimy",
        prompt=(
            "Podaj antonimy słów: gorący, ciężki, wcześnie, otwierać.\n"
            "Format: cztery pary `słowo - antonim`, każda w nowej linii."
        ),
        max_tokens=200,
        evaluator=any_group([["zimny", "chłodny"], ["lekki"], ["późno", "pozno"], ["zamykać", "zamykac"]]),
        expect="zimny / lekki / późno / zamykać",
    )
]


def fill() -> None:
    register(_T)
