"""stat-percentyl — Statystyka: kwartyle i IQR

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _labeled_value(text: str, label_rx: str, expected: float, tol: float = 1e-9) -> bool:
    """Pełna wartość liczbowa przy etykiecie (F0439).

    Dawne podciągi ('mediana:7', 'q1:2.5', 'iqr:4') zaliczały 70, 2,55
    i 40. Tu token liczbowy jest parsowany w całości i porównywany
    z oczekiwaną wartością — prefiks nie wystarcza.
    """
    import re as _re

    for m in _re.finditer(label_rx + r"\s*[:=]?\s*(-?\d+(?:[.,]\d+)?)",
                          text or "", _re.IGNORECASE):
        try:
            if abs(float(m.group(1).replace(",", ".")) - expected) <= tol:
                return True
        except ValueError:
            continue
    return False

def _iqr(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {"Q1 2,5": _labeled_value(body, r"q1", 2.5),
              "Q3 6,5": _labeled_value(body, r"q3", 6.5),
              "IQR 4": _labeled_value(body, r"iqr", 4)}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="stat-percentyl", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: kwartyle i IQR",
         prompt=("Zbiór: 1, 2, 3, 4, 5, 6, 7, 8. Podaj Q1, Q3 i IQR (metoda: mediana dolnej i górnej połowy). "
                 "Format: `Q1: X, Q3: Y, IQR: Z`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _iqr(t),
         expect="Q1: 2,5, Q3: 6,5, IQR: 4 (mediana dolnej połowy 1-4 = 2,5; górnej 5-8 = 6,5).")
]


def fill() -> None:
    register(_T)
