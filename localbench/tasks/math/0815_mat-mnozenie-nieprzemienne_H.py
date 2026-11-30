# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-mnozenie-nieprzemienne
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""mat-mnozenie-nieprzemienne — Macierze: mnożenie nie jest przemienne

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _both_products(text: str) -> tuple[float, str]:
    """A·B = [[2,1],[4,3]] oraz B·A = [[3,4],[1,2]] — kolejność ma znaczenie."""
    import re

    body = (text or "").replace(" ", "")
    if len(body) < 5:
        return 0.0, "pusta odpowiedź"
    matrices = [[float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", g)]
                for g in re.findall(r"\[\[[^\[\]]*\]\s*,\s*\[[^\[\]]*\]\]", body)]
    has_ab = [2, 1, 4, 3] in matrices
    has_ba = [3, 4, 1, 2] in matrices
    if has_ab and has_ba:
        return 1.0, "poprawnie: A·B = [[2,1],[4,3]], B·A = [[3,4],[1,2]]"
    if has_ab or has_ba:
        return 0.5, "podano tylko jeden z iloczynów (lub jeden jest błędny)"
    if not matrices:
        return 0.0, "nie rozpoznano macierzy w odpowiedzi"
    return 0.0, f"błędne macierze: {matrices[:2]}"

_T: list[Task] = [
    Task(key="mat-mnozenie-nieprzemienne", domain="macierze", level=4, lang="pl", tags=["edge"],
         title="Macierze: mnożenie nie jest przemienne",
         prompt=("A = [[1, 2], [3, 4]], B = [[0, 1], [1, 0]]. Podaj A·B oraz B·A. "
                 "Format: `A·B = [[..],[..]], B·A = [[..],[..]]`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _both_products(t),
         expect="A·B = [[2, 1], [4, 3]], B·A = [[3, 4], [1, 2]] — iloczyn macierzy nie jest przemienny.")
]


def fill() -> None:
    register(_T)
