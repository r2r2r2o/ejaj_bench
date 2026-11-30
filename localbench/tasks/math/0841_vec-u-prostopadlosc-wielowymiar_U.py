# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vec-u-prostopadlosc-wielowymiar
# verifier_kind=rubric_judge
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
"""vec-u-prostopadlosc-wielowymiar — Wektory: dopełnienie ortogonalne w R⁴ (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vec-u-prostopadlosc-wielowymiar", domain="wektory", level=6, tags=["statyczna"],
             title="Wektory: dopełnienie ortogonalne w R⁴ (ultra hard)",
             prompt=(
                 "W R⁴ masz podprzestrzeń rozpiętą na dwóch wektorach. Jak znaleźć wymiar jej "
                 "dopełnienia ortogonalnego i jak je opisać?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["rząd", "rzęd", "rzed", "rank"],
                 ["4 − r", "4 - r", "4-r", "4 − rank", "4 - rank", "n − r", "n - r", "n-r"],
                 ["jądr", "jadr", "kernel", "null space", "przestrzeń zerowa"],
                 ["układ jednorodny", "uklad jednorodny", "= 0", "=0", "ax = 0", "ax=0"],
             ]),
             solution=(
                 "Nie zakładając niezależności, nie da się podać jednej liczby. "
                 "Utwórz macierz A, której wierszami są oba wektory; niech r = rank(A). "
                 "Wymiar dopełnienia to 4 - r, a samo dopełnienie to jądro układu "
                 "jednorodnego Ax = 0, czyli a·x = 0 i b·x = 0. Dla dwóch wektorów "
                 "niezależnych r = 2 i wymiar wynosi 2; dla dwóch identycznych niezerowych "
                 "r = 1 i wymiar wynosi 3; dla dwóch zerowych r = 0 i wymiar wynosi 4."
             ),
             expect="Wymiar 4 − rank(A); dopełnienie to jądro układu Ax = 0. Wynik 2 wymaga niezależności.")
]


def fill() -> None:
    register(_T)
