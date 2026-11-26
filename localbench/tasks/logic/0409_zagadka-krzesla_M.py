"""zagadka-krzesla — Zagadka: spotkanie w drodze

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _eval_fly(text: str) -> tuple[float, str]:
    import re as _re

    body = (text or "").lower()
    # Treść zadania zawiera „75 km/h" (prędkość muchy), więc SAMA LICZBA 75 nie może
    # być dowodem — trzeba ją podać jako DYSTANS muchy: po „Mucha:" albo przy „km".
    m = _re.search(r"mucha\s*:?\s*\**?\s*(\d+(?:[.,]\d+)?)", body)
    if m and abs(float(m.group(1).replace(",", ".")) - 75.0) < 1e-6:
        return 1.0, "75 km — poprawnie (czas do zderzenia 1 h × 75 km/h)"
    if _re.search(r"(?:przeleci|przelatuje|przeleciała|przeleciala|lącznie|łącznie)\D{0,12}75", body):
        return 1.0, "75 km — poprawnie (wielkość opisana słownie)"
    return 0.0, f"oczekiwano 75 km jako DYSTANSU muchy, jest: {text.strip()[:80]!r}"

_T: list[Task] = [
    Task(
        key="zagadka-krzesla", domain="logika", difficulty=3, lang="pl", tags=["zagadka"],
        title="Zagadka: spotkanie w drodze",
        prompt=(
            "Dwa pociągi dzieli 100 km, jadą naprzeciw siebie po 50 km/h. Mucha startuje z pierwszego pociągu "
            "i leci do drugiego z prędkością 75 km/h, zawraca i tak w kółko, aż pociągi się zderzą. "
            "Ile kilometrów przeleci mucha? Format: `Mucha: <liczba> km`."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _eval_fly(text),
        expect="75 km (pociągi jadą do spotkania 1 h)",
    )
]


def fill() -> None:
    register(_T)
