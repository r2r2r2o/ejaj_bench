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
        key="logika-rycerze", domain="logika", difficulty=2,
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
