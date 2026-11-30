# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-wymiar-przestrzeni
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""vec-wymiar-przestrzeni — Wektory: liniowa niezależność

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _indep(text: str) -> tuple[float, str]:
    from localbench.util import fold_diacritics
    body = fold_diacritics((text or '').lower())
    det = re.search(r'\b(?:det|wyznacznik)\s*(?:=|wynosi|to)\s*([+-]?\d+(?:[.,]\d+)?)', body)
    ok_det = bool(det and float(det.group(1).replace(',', '.')) == 1)
    explicit_no = re.search(r'\b(?:niezalezn\w*\s*:\s*nie|nie\s+(?:sa|jest)\s+(?:liniowo\s+)?niezalezn\w*)', body)
    yes = re.search(r'\bniezalezn\w*\s*:\s*tak\b|\btak\b|\b(?:sa|jest)\s+(?:liniowo\s+)?niezalezn\w*', body)
    ok_yes = bool(yes and not explicit_no)
    return (1.0 if ok_det and ok_yes else 0.0), f"det=1 {ok_det} | niezależne {ok_yes}"

_T: list[Task] = [
    Task(key="vec-wymiar-przestrzeni", domain="wektory", level=2, lang="pl",
         title="Wektory: liniowa niezależność",
         prompt=("Czy wektory [1, 2, 3], [0, 1, 4] i [5, 6, 0] są liniowo niezależne? Podaj wyznacznik "
                 "macierzy z tych wektorów i odpowiedź tak/nie. Format: `det = X, niezależne: tak/nie`."),
         max_tokens=400,
         evaluator=lambda t, _=(""): _indep(t),
         expect="det = 1 (≠ 0), więc tak — wektory są liniowo niezależne.")
]


def fill() -> None:
    register(_T)
