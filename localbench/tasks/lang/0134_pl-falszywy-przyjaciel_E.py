# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-falszywy-przyjaciel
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""pl-falszywy-przyjaciel — Pułapki tłumaczeniowe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="pl-falszywy-przyjaciel", domain="polski", level=2,
        title="Pułapki tłumaczeniowe",
        prompt=(
            "Co znaczy angielskie słowo `eventually`? Odpowiedz po polsku, jednym słowem lub krótkim zwrotem. "
            "Uwaga: to nie jest 'ewentualnie'."
        ),
        max_tokens=200,
        evaluator=any_group([["ostatecznie", "w końcu", "w koncu", "finalnie", "wreszcie", "z czasem", "w końcowym"]]),
        expect="ostatecznie / w końcu",
    )
]


def fill() -> None:
    register(_T)
