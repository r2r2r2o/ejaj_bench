# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-uklad-macierzowy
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""mat-uklad-macierzowy — Macierze: układ równań

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _has_numbers(text: str, values: list[float]) -> bool:
    from localbench.util import numbers

    found = numbers(text or "")
    return all(any(abs(f - v) <= 2e-3 * max(1.0, abs(v)) for f in found) for v in values)

def _linear_system(text: str) -> tuple[float, str]:
    import re

    body = text or ""
    if len(body.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    if not re.search(r"[xy]", body, re.I):
        return 0.0, "brak odpowiedzi x/y"
    def values(var):
        raw = re.findall(var + r"\s*=\s*([-+−]?\d+(?:[.,]\d+)?)", body, re.I)
        try:
            return [float(v.replace(",", ".").replace("−", "-")) for v in raw]
        except ValueError:
            return [float('nan')]
    xs, ys = values('x'), values('y')
    ok_x = all(abs(v - 3) < 1e-9 for v in xs) if xs else _has_numbers(body, [3])
    ok_y = all(abs(v - 1) < 1e-9 for v in ys) if ys else _has_numbers(body, [1])
    return round(0.5 * ok_x + 0.5 * ok_y, 2), f"x=3 {'ok' if ok_x else 'NIE'} | y=1 {'ok' if ok_y else 'NIE'}"

_T: list[Task] = [
    Task(key="mat-uklad-macierzowy", domain="macierze", level=2, lang="pl",
         title="Macierze: układ równań",
         prompt=("Rozwiąż układ: 2x + y = 7, x − y = 2 (metodą macierzową lub przez podstawienie). "
                 "Format: `x = X, y = Y`."),
         max_tokens=900,
         evaluator=lambda t, _=(""): _linear_system(t),
         expect="x = 3, y = 1.")
]


def fill() -> None:
    register(_T)
