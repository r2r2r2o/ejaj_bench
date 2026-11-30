# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-rycerze
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""logika-rycerze — Rycerze i łotrzy

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_knights(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    a_liar = "a: łotr" in body or "a: lotr" in body or "a=łotr" in body or "a jest łotrem" in body
    b_knight = "b: rycerz" in body or "b=rycerz" in body or "b jest rycerz" in body
    score = 0.5 * a_liar + 0.5 * b_knight
    return score, f"A łotr={a_liar}, B rycerz={b_knight}"

_T: list[Task] = [
    Task(
        key="logika-rycerze", domain="logika", level=2,
        title="Rycerze i łotrzy",
        prompt=(
            "Na wyspie każdy mieszkaniec albo zawsze mówi prawdę (rycerz), albo zawsze kłamie (łotr).\n"
            "Spotykasz A i B. A mówi: 'Oboje jesteśmy łotrami'. Kim jest A, a kim B?\n"
            "Format: `A: <rycerz/łotr>, B: <rycerz/łotr>`."
        ),
        max_tokens=300,
        evaluator=lambda text, _r=(""): _eval_knights(text),
        expect="A: łotr, B: rycerz",
    )
]


def fill() -> None:
    register(_T)
