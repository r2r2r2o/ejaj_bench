# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-pulapka-0-9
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
"""mat-pulapka-0-9 — Pułapka: 0.1 + 0.2

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw
import math

_T: list[Task] = [
    Task(key="mat-pulapka-0-9", domain="matematyka", level=2, lang="pl", tags=["edge"],
         title="Pułapka: 0.1 + 0.2",
         prompt=("Dlaczego w Pythonie `0.1 + 0.2 == 0.3` daje `False`? Podaj wynik `0.1+0.2` z 17 cyframi i sposób "
                 "porównywania liczb zmiennoprzecinkowych (jedna funkcja z `math`)."),
         max_tokens=650,
         evaluator=kw([("binarne", ["binarn", "ieee", "float", "nie da się", "niedokładn", "niedokladn", "2^-"]),
                       ("wynik", ["0.30000000000000004", "0.3000000000000000", "30000000000000004"]),
                       ("isclose", ["isclose", "tolerancj", "epsilon", "ulp"])]),
         expect="0.30000000000000004 — ułamki dziesiętne nie są dokładnie reprezentowalne binarnie (IEEE 754). "
                "Porównuj przez `math.isclose(a, b, rel_tol=1e-9)`.")
]


def fill() -> None:
    register(_T)
