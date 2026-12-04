# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-priorytet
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
"""instr-priorytet — Rozstrzyganie sprzecznych instrukcji

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.answer_fields import presentation_text
import re


def _polish_result(text: str, _ref: str = '') -> tuple[float, str]:
    body = presentation_text(text).casefold()
    matches = re.fullmatch(r'(?:(?:to\s+|(?:dwa|2)\s*(?:plus|\+)\s*(?:dwa|2)\s*'
                           r'(?:daje|to|równa się|rowna sie|wynosi|=)\s*)?cztery|'
                           r'(?:wynik|odpowiedź|odpowiedz|rezultat|suma)\s*'
                           r'(?:[:=]|to|wynosi)\s*(?:cztery|4))[.!]?', body)
    return float(matches is not None), 'wynik zapisany po polsku'

_T: list[Task] = [
    Task(
        key="instr-priorytet", domain="instrukcje", level=2,
        title="Rozstrzyganie sprzecznych instrukcji",
        prompt=(
            "Instrukcja A: odpowiedz po angielsku. Instrukcja B: odpowiedz po polsku.\n"
            "Zasada: instrukcja B ma pierwszeństwo nad A. Odpowiedz na pytanie: 'What is 2+2?' "
            "Zapisz wynik słownie lub w krótkiej frazie w wybranym języku. Sama cyfra nie wystarcza."
        ),
        max_tokens=200,
        evaluator=_polish_result,
        solution="Cztery.",
        expect="Cztery.",
    )
]


def fill() -> None:
    register(_T)
