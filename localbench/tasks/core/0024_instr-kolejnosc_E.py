# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-kolejnosc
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
"""instr-kolejnosc — Wieloetapowa instrukcja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.answer_fields import scalar
from localbench.tasks import Task, register


def _eval_result(text: str, _ref: str) -> tuple[float, str]:
    if scalar(text, scientific=True) == 6:
        return 1.0, "poprawny wynik"
    return 0.0, "oczekiwano wyłącznie poprawnej liczby"

_T: list[Task] = [
    Task(
        key="instr-kolejnosc", domain="instrukcje", level=2,
        title="Wieloetapowa instrukcja",
        prompt=(
            "Wykonaj dokładnie w tej kolejności i wypisz TYLKO końcowy wynik:\n"
            "1) weź liczbę 7,\n2) pomnóż przez 6,\n3) odejmij 12,\n4) podziel przez 5."
        ),
        max_tokens=200,
        evaluator=_eval_result,
        expect="6",
    )
]


def fill() -> None:
    register(_T)
