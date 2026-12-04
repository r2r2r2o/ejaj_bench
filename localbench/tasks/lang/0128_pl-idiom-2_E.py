# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-idiom-2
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
"""pl-idiom-2 — Dopasowanie powiedzeń do znaczeń

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="pl-idiom-2", domain="polski", level=2,
        title="Dopasowanie powiedzeń do znaczeń",
        prompt=(
            "Dopasuj powiedzenia do znaczeń (każde z literą):\n"
            "1) 'Bułka z masłem'  2) 'Robić z igły widły'  3) 'Mieć muchy w nosie'\n"
            "A. wyolbrzymiać problem  B. być złym/obrażonym  C. coś bardzo łatwego\n"
            "Format: `1-LITERA, 2-LITERA, 3-LITERA`."
        ),
        max_tokens=200,
        evaluator=matches(r"\A\s*1\s*[-–]\s*c\s*,\s*2\s*[-–]\s*a\s*,\s*3\s*[-–]\s*b\s*\.?\s*\Z"),
        expect="1-C, 2-A, 3-B",
    )
]


def fill() -> None:
    register(_T)
