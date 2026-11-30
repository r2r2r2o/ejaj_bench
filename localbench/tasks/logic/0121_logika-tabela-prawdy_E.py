# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-tabela-prawdy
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
"""logika-tabela-prawdy — Tabela prawdy i tautologia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_tautology(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    yes = "tak" in body[:40]
    reason = any(k in body for k in ("implikacj", "nie może", "zawsze", "prawdziw", "wynika"))
    score = 0.6 * yes + 0.4 * reason
    return score, f"tak={yes}, uzasadnienie={reason}"

_T: list[Task] = [
    Task(
        key="logika-tabela-prawdy", domain="logika", level=2,
        title="Tabela prawdy i tautologia",
        prompt=(
            "Zbadaj formułę: (p ∧ q) → p. Czy jest tautologią? Odpowiedz `Tautologia: tak/nie` "
            "i w jednym zdaniu uzasadnij."
        ),
        max_tokens=250,
        evaluator=lambda text, _r=(""): _eval_tautology(text),
        expect="Tautologia: tak, ponieważ jeśli p i q są prawdziwe, to p jest prawdziwe, więc implikacja zawsze daje prawdę.",
    )
]


def fill() -> None:
    register(_T)
