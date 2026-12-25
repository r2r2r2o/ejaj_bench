# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-schody
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""edge-schody — Pułapka: schody

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _stairs(text: str) -> tuple[float, str]:
    import re as _re

    body = _re.sub(r"[*`]", "", (text or "").lower())
    num = r"-?\d+(?:[.,]\d+)?"
    pairs = _re.finditer(
        rf"\bkondygnacj[ae]\s*:\s*({num})(?![\w]|[.,]\d|\s*/)|"
        rf"(?<![\w.,-])({num})\s+kondygnacj(?:e|i)\b", body,
    )
    values = [m.group(1) or m.group(2) for m in pairs]
    if not values:
        return 0.0, "brak liczby kondygnacji w odpowiedzi"
    return (1.0 if all(v == "4" for v in values) else 0.0), f"oczekiwano 4; podano {values}"

_T: list[Task] = [
    Task(key="edge-schody", domain="logika", level=2, lang="pl", tags=["edge"],
         title="Pułapka: schody",
         prompt=("Wchodzisz z parteru (poziom 0) na 4. piętro. O ile kondygnacji wyżej się znajdziesz? "
                 "Format: `Kondygnacje: <liczba>`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _stairs(t),
         expect="Kondygnacje: 4",
         solution="Kondygnacje: 4")
]


def fill() -> None:
    register(_T)
