# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-m-turing-zatrzymanie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""fil-m-turing-zatrzymanie — Obliczalność: problem zatrzymania

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _turing_zatrzymanie(text: str, _reference: str = '') -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower()).strip()
    body = re.sub(r'^```[a-z]*\s*', '', body)
    if not re.match(r'^nie\b', body):
        return 0.0, 'wymagany początek NIE'
    if not re.search(r'\b(?:turing\w*|halting|nierozstrzygaln\w*)\b', body):
        return 0.5, 'brak nazwy twierdzenia lub nierozstrzygalności'
    if re.search(r'(?:jednak|ale|natomiast|w rzeczywistosci)\s+(?:tak\s*[,—:-]?\s*)?istnieje\s+algorytm', body):
        return 0.0, 'sprzeczny wniosek o istnieniu algorytmu'
    return 1.0, 'NIE i twierdzenie Turinga'

_T: list[Task] = [
    Task(key="fil-m-turing-zatrzymanie", domain="filozofia", level=3,
             title="Obliczalność: problem zatrzymania",
             prompt=(
                 "Czy istnieje algorytm, który dla każdego programu i danych wejściowych "
                 "rozstrzyga, czy program się zatrzyma? Odpowiedz TAK/NIE i podaj nazwę "
                 "twierdzenia."
             ),
             max_tokens=400,
             evaluator=_turing_zatrzymanie,
             solution="NIE — problem zatrzymania jest nierozstrzygalny (twierdzenie Turinga, 1936). Nie istnieje taki algorytm.",
             expect="NIE — problem zatrzymania jest nierozstrzygalny (Turing 1936). "
                    "Dowód przez przekątnię: program, który pyta o siebie, daje sprzeczność.")
]


def fill() -> None:
    register(_T)
