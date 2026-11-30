# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-h-rollup-vs-cube
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""olap-h-rollup-vs-cube — OLAP: ROLLUP vs CUBE (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-h-rollup-vs-cube", domain="olap", level=4, tags=["edge", "statyczna"],
             title="OLAP: ROLLUP vs CUBE (hard)",
             prompt=(
                 "Czym różni się `GROUP BY ROLLUP(a, b)` od `GROUP BY CUBE(a, b)`? Podaj liczbę "
                 "grup i kiedy które wybrać."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["hierarch", "poziom", "narastaj", "subtotal", "częściow", "czesciow"],
                 ["2^n", "wszystkich kombinacji", "wszystkie kombinacje", "pełny", "pelny", "iloczyn"],
                 ["3 poziom", "n+1", "trzy grup", "3 grup", "n + 1"],
                 ["5", "maryt", "cztery grup", "4 grup", "pięć grup", "piec grup"],
             ]),
             solution=(
                 "ROLLUP zwija po hierarchii: (a,b), (a), () — daje n+1 = 3 grupy dla dwóch "
                 "kolumn. CUBE liczy WSZYSTKIE kombinacje, 2^n = 4 grupy: (a,b), (a), (b), (). "
                 "Razem z wierszami bazowymi daje to 5 grup wynikowych. ROLLUP wybieramy dla "
                 "hierarchii (rok → miesiąc → total), CUBE gdy naprawdę potrzebne przecięcie w "
                 "obu kierunkach."
             ),
             expect="ROLLUP = n+1 (3), CUBE = 2^n (4) kombinacje; razem 5 wierszy wynikowych.")
]


def fill() -> None:
    register(_T)
