# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-mediana
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""stat-mediana — Statystyka: mediana parzystej próby

Poziom E (easy). Plik wygenerowany w podziale P3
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

def _desc(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {"średnia 9": _labeled_value(body, r"(?:średnia|srednia)", 9),
              "mediana 7": _labeled_value(body, r"mediana", 7),
              "dominanta 7": _labeled_value(body, r"dominanta", 7)}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="stat-mediana", domain="statystyka", level=2, lang="pl", title="Statystyka: mediana parzystej próby",
         prompt=("Zbiór: 3, 7, 7, 19. Podaj średnią, medianę i dominantę. "
                 "Format: `średnia: X, mediana: Y, dominanta: Z`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _desc(t),
         expect="średnia: 9, mediana: 7, dominanta: 7 (mediana = (7+7)/2 = 7).")
]


def fill() -> None:
    register(_T)
