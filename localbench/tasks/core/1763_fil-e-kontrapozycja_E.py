"""fil-e-kontrapozycja — Logika: kontrapozycja

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _kontrapozycja(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    body = body.split("→")[0] if "→" in body and "jeśli" in body else body
    ante = re.search(r"(?:nie\s+jest\s+podzieln\w*|niepodzieln\w*)\s+przez\s+2\b", body)
    cons = re.search(r"(?:nie\s+jest\s+podzieln\w*|niepodzieln\w*)\s+przez\s+4\b", body)
    ok = bool(ante and cons and ante.start() < cons.start())
    return (1.0, "poprawna kontrapozycja") if ok else (0.0, "wymagane: niepodzielna przez 2 implikuje niepodzielna przez 4")

_T: list[Task] = [
    Task(key="fil-e-kontrapozycja", domain="filozofia", difficulty=2,
             title="Logika: kontrapozycja",
             prompt=(
                 "Zdanie: „Jeśli liczba jest podzielna przez 4, to jest podzielna przez 2”. "
                 "Podaj zdanie logicznie RÓWNOWAŻNE (kontrapozycję)."
             ),
             max_tokens=350,
             evaluator=lambda text, _r="": _kontrapozycja(text),
             solution="Jeśli liczba nie jest podzielna przez 2, to nie jest podzielna przez 4 (p → q ≡ ¬q → ¬p).",
             expect="p → q ≡ ¬q → ¬p: „Jeśli liczba NIE jest podzielna przez 2, "
                    "to NIE jest podzielna przez 4”.")
]


def fill() -> None:
    register(_T)
