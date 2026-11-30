# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-zaokraglanie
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
"""mat-zaokraglanie — Pułapka: zaokrąglanie

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _rounding(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    # Wynik jest podawany na początku, a 2.68 może wystąpić dalej jako
    # wartość oczekiwana przy dziesiętnym ROUND_HALF_UP.
    first = re.search(r"(?<![\d.,])2[.,]6[78](?!\d)", body)
    result = bool(first and first.group().replace(",", ".") == "2.67")
    reason = any(w in body for w in ("binarn", "float", "reprezent", "ieee", "poniżej", "ponizej", "niedokład", "niedoklad"))
    decimal = any(w in body for w in ("decimal", "quantize"))
    score = (int(result) + int(reason) + int(decimal)) / 3
    # Sam opis binarnego float i Decimal nie rekompensuje błędnego wyniku.
    if not result:
        score = min(score, 0.5)
    return score, f"wynik={'ok' if result else 'NIE'} | powód={'ok' if reason else 'NIE'} | decimal={'ok' if decimal else 'NIE'}"

_T: list[Task] = [
    Task(key="mat-zaokraglanie", domain="matematyka", level=2, lang="pl", title="Pułapka: zaokrąglanie",
         prompt=("Ile to `round(2.675, 2)` w Pythonie i dlaczego nie 2.68? Podaj wynik oraz jak poprawnie "
                 "zaokrąglić do pieniędzy (jedna funkcja/moduł)."),
         max_tokens=500,
         evaluator=lambda t, _="": _rounding(t),
         expect="2.67 — 2.675 nie jest dokładnie reprezentowalne i wypada odrobinę poniżej. Do pieniędzy: "
                "`decimal.Decimal`, `quantize(Decimal('0.01'), ROUND_HALF_UP)`.")
]


def fill() -> None:
    register(_T)
