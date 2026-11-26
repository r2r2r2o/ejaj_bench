"""crypto-dh — Kryptografia: Diffie-Hellman

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _labeled_nums(pairs: list[tuple[str, float]]):
    """F0460/F0461: każda nazwana wielkość zweryfikowana przy swojej etykiecie.

    nums_all sprawdzał tylko obecność liczb — permutacja etykiet (n↔phi,
    A↔B) dawała 1.0. Tu: parsowanie przypisań `etykieta = liczba`.
    """

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = (text or "").lower()
        if len(body.strip()) < 2:
            return 0.0, "pusta odpowiedź"
        found: dict[str, float] = {}
        for lab, val in re.findall(r"([a-zφ]+)\s*=\s*(-?\d+(?:\.\d+)?)", body):
            found.setdefault(lab, float(val))
        hits = [abs(found.get(lab, float("nan")) - exp) < 1e-6 for lab, exp in pairs]
        notes = [f"{lab}={exp:g}={'ok' if h else 'NIE'}" for (lab, exp), h in zip(pairs, hits)]
        # Bez round(): dokładne ułamki jak F0439 (test pinuje approx(2/3)).
        return sum(hits) / len(pairs), " | ".join(notes)

    # Dobicie 2026-11-24: gołe litery ([d],[a]) to nie frazy wymagane, tylko
    # etykiety parsowania `etykieta = liczba` — requires to pełne przypisania.
    _ev.requires = [[f"{lab} = {exp:g}"] for lab, exp in pairs]  # type: ignore[attr-defined]
    return _ev

_T: list[Task] = [
    Task(key="crypto-dh", domain="kryptografia", difficulty=3, lang="pl",
         title="Kryptografia: Diffie-Hellman",
         prompt=("Uzgodniono p = 23, g = 5. Alicja ma sekret a = 6, Bob b = 15. Podaj klucz publiczny "
                 "Alicji, publiczny Boba i wspólny sekret. Format: `A = X, B = Y, K = Z`."),
         max_tokens=400,
         evaluator=_labeled_nums([("a", 8), ("b", 19), ("k", 2)]),
         expect="A = 8, B = 19, K = 2 (5⁶ mod 23 = 8, 5¹⁵ mod 23 = 19, 19⁶ mod 23 = 2).")
]


def fill() -> None:
    register(_T)
