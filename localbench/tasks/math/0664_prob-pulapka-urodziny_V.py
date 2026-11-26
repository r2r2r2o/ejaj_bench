"""prob-pulapka-urodziny — Edge case: paradoks urodzin

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _birthday(text: str) -> tuple[float, str]:
    """23 musi być TWIERDZONE, nie odrzucone (F0432): '23 nie wystarczy'
    z uzasadnieniem dostawało pełny kredyt za samą obecność tokenu."""
    import re as _re

    from localbench.util import has_asserted_number

    body = text or ""
    if len(body.strip()) < 3 or not _re.search(r"\b23\b", body):
        return 0.0, f"oczekiwano 23 osób, jest {body[:50]!r}"
    # Lokalnie: '23 (osoby) nie wystarczy/starczy' i 'nie wystarczy 23' —
    # generyczne markery util nie znają czasownika 'wystarczyć'.
    local_rej = []
    for m in _re.finditer(r"\b23\b", body):
        after = body[m.end():m.end() + 40]
        before = body[max(0, m.start() - 40):m.start()]
        if (_re.match(r"\s*(?:os[oó]b\w*\s+)?nie\s+(?:wystarcz\w*|starcz\w*)\b", after, _re.IGNORECASE)
                or _re.search(r"nie\s+(?:wystarcz\w*|starcz\w*)\s*(?:os[oó]b\w*\s*)?$", before, _re.IGNORECASE)):
            local_rej.append(m)
    if len(local_rej) == len(_re.findall(r"\b23\b", body)):
        return 0.0, "23 odrzucone ('nie wystarczy'), nie twierdzone"
    if not has_asserted_number(body, 23, 0.0):
        return 0.0, "23 odrzucone, nie twierdzone"
    low = body.lower()
    expl = any(k in low for k in ("par", "253", "50%", "połow", "polow"))
    return (1.0 if expl else 0.75), "23 + " + ("uzasadnienie" if expl else "brak uzasadnienia")

_T: list[Task] = [
    Task(key="prob-pulapka-urodziny", domain="prawdopodobienstwo", difficulty=4, lang="pl", tags=["edge"],
         title="Edge case: paradoks urodzin",
         prompt=("Ile osób w grupie wystarczy, by prawdopodobienstwo powtórzenia daty urodzin przekroczyło 50%? "
                 "Podaj liczbę i uzasadnij jednym zdaniem (dlaczego tak mało). Format: `Osób: <liczba>`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _birthday(t),
         expect="Osób: 23 — par jest C(23,2) = 253, więc mimo 365 dni szansa kolizji przekracza 50%.")
]


def fill() -> None:
    register(_T)
