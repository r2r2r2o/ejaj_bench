"""clean-naming — Czysty kod: nazewnictwo i komentarze

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _clean_naming(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "nazwy": any(k in body for k in ("nazw", "calc", "czyteln")),
        "komentarze": any(k in body for k in ("komentar", "#", "zbędn")),
        "magiczna liczba": any(k in body for k in ("1.23", "magicz", "stał", "stala")),
        "zagnieżdżenie/długość": any(k in body for k in ("zagnieżdż", "poziom", "dług", "early return", "wcześnie")),
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(
        key="clean-naming", domain="programowanie", difficulty=2, lang="pl",
        title="Czysty kod: nazewnictwo i komentarze",
        prompt=(
            "Oceń fragment kodu pod kątem czystości (nazwy, komentarze, długość funkcji) i podaj 3 konkretne "
            "poprawki. Każda w osobnej linii.\n\n"
            "```python\n"
            "def calc(d):\n"
            "    # petla\n"
            "    s = 0\n"
            "    for i in d:\n"
            "        if i['t'] == 1 and i['s'] > 0 and i['d'] is not None:\n"
            "            s += i['a'] * 1.23\n"
            "    return s  # zwraca sume\n"
            "```"
        ),
        max_tokens=750,
        evaluator=lambda text, _r=(""): _clean_naming(text),
        expect="nazwy (calc, s, d), komentarze zbędne, magiczna liczba 1.23 → stała, długość/poziom zagnieżdżenia",
    )
]


def fill() -> None:
    register(_T)
