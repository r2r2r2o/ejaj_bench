# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-percentyl
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""stat-percentyl — Statystyka: kwartyle i IQR

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

def _labeled_value(text: str, label_rx: str, expected: float, tol: float = 1e-9) -> bool:
    """Wartość przy OSTATNIEJ etykiecie pola (karta 138 core-v1; F0439: token liczbowy w całości).

    Odrzucone wartości („(a nie Q1: 2,5)”, „zamiast …”) są pomijane, a alternatywa
    („Q1: 2,5 lub 2”) unieważnia pole.
    """
    import re as _re
    body = fold_diacritics(presentation_text(text or '')).casefold()
    body = _re.sub(r'\((?:a\s+)?(?:nie|zamiast)\b[^)]*\)|\b(?:a\s+nie|zamiast)\b[^.;\n)]*', ' ', body)
    # `rest` kończy się przed następną etykietą, żeby późniejsza poprawka w tej samej linii była osobną etykietą.
    labels = list(_re.finditer(label_rx + r"\s*[:=]?\s*(-?\d+(?:[.,]\d+)?)"
                               r"(?P<rest>(?:(?!\b(?:q1|q3|iqr)\b)[^;\n])*)", body))
    if not labels:
        return False
    last = labels[-1]
    segment = _re.split(r',\s|\b(?:q1|q3|iqr)\b', last.group('rest'), maxsplit=1)[0]
    if _re.search(r'\b(?:lub|albo|czy|or|ewentualnie)\b', segment):
        return False
    return abs(float(last.group(1).replace(",", ".")) - expected) <= tol


def _iqr(text: str) -> tuple[float, str]:
    body = text or ""
    checks = {"Q1 2,5": _labeled_value(body, r"\bq1\b", 2.5),
              "Q3 6,5": _labeled_value(body, r"\bq3\b", 6.5),
              "IQR 4": _labeled_value(body, r"\biqr\b", 4)}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="stat-percentyl", domain="statystyka", level=3, lang="pl", title="Statystyka: kwartyle i IQR",
         prompt=("Zbiór: 1, 2, 3, 4, 5, 6, 7, 8. Podaj Q1, Q3 i IQR (metoda: mediana dolnej i górnej połowy). "
                 "Format: `Q1: X, Q3: Y, IQR: Z`."),
         max_tokens=500,
         evaluator=lambda t, _=(""): _iqr(t),
         expect="Q1: 2,5, Q3: 6,5, IQR: 4 (mediana dolnej połowy 1-4 = 2,5; górnej 5-8 = 6,5).")
]


def fill() -> None:
    register(_T)
