"""mat-wartosci-wlasne — Macierze: wartości własne 2×2

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _eigen(text: str) -> tuple[float, str]:
    """Wymaga dwóch WARTOŚCI własnych przy etykiecie λ (albo słowie 'wartość własna')."""
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    marker = re.search(r"(λ|warto[śs][ćc]i?\s*własn|warto[śs][ćc]i?\s*wlasn|eigenvalue)", body, re.I)
    if not marker:
        return 0.0, "brak etykiety λ / wartości własnych"
    tail = body[marker.start():]
    pairs = [float(x) for x in re.findall(r"λ\s*[_0-9]*\s*[:=]?\s*([-−]?\d+(?:[.,]\d+)?)", tail)]
    if not pairs:
        series = [float(x.replace(",", ".")) for x in re.findall(r"[-−]?\d+(?:[.,]\d+)?", tail)]
        pairs = series[:4]
    norm = {int(round(abs(v))) for v in pairs}
    ok = {1, 3} <= norm and not ({2, 4} <= norm)
    return (1.0 if ok else 0.0), ("poprawnie λ = 1 i 3" if ok else f"oczekiwano λ ∈ {{1, 3}}, jest {sorted(norm)}")

_T: list[Task] = [
    Task(key="mat-wartosci-wlasne", domain="macierze", difficulty=3, lang="pl",
         title="Macierze: wartości własne 2×2",
         prompt=("Podaj wartości własne macierzy [[2, 1], [1, 2]]. Format: `λ₁ = X, λ₂ = Y`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _eigen(t),
         expect="λ = 3 i λ = 1 (det(A − λI) = (2−λ)² − 1).")
]


def fill() -> None:
    register(_T)
