"""log-cnf — Logika: postać CNF

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _cnf(text: str) -> tuple[float, str]:
    """Sprawdza dwie klauzule i spójnik między nimi, z dopuszczeniem przemienności."""
    body = (text or "").lower()
    m = re.search(r"(?:cnf\s*[:=]\s*)?\(([^()]*)\)\s*(∧|&|\band\b)\s*\(([^()]*)\)", body)
    if not m:
        return 0.0, "wymagana koniunkcja dwóch klauzul CNF"
    clauses = []
    for part in (m.group(1), m.group(3)):
        literals = re.split(r"\s*(?:∨|\||\bor\b)\s*", part.strip())
        parsed = []
        for lit in literals:
            lm = re.fullmatch(r"\s*(¬|~|!|not\s+)?\s*([abc])\s*", lit)
            if not lm:
                return 0.0, "niepoprawny literał lub spójnik klauzuli"
            parsed.append((bool(lm.group(1)), lm.group(2)))
        clauses.append(frozenset(parsed))
    expected = {frozenset({(True, "a"), (False, "b")}), frozenset({(True, "b"), (False, "c")})}
    ok = set(clauses) == expected
    return (1.0, "poprawna koniunkcja klauzul") if ok else (0.0, "błędne klauzule CNF")

_T: list[Task] = [
    Task(key="log-cnf", domain="logika", difficulty=3, lang="pl",
         title="Logika: postać CNF",
         prompt=("Zapisz w CNF formułę (A → B) ∧ (B → C). Format: `CNF: <formuła>`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _cnf(t),
         expect="CNF: (¬A ∨ B) ∧ (¬B ∨ C).")
]


def fill() -> None:
    register(_T)
