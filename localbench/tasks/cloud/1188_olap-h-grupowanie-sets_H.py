# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-h-grupowanie-sets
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""olap-h-grupowanie-sets — OLAP: GROUPING SETS (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-h-grupowanie-sets", domain="olap", level=4, tags=["edge", "statyczna"],
             title="OLAP: GROUPING SETS (hard)",
             prompt=(
                 "Potrzebujesz jednego zapytania, które zwróci sprzedaż: (1) wg kraju "
                 "i roku, (2) tylko wg kraju, (3) tylko wg roku, (4) łącznie. "
                 "Podaj konstrukcję SQL, która to robi w JEDNYM przebiegu, i wyjaśnij, "
                 "czym różni się od UNION ALL."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["grouping sets", "grouping sets"],
                 ["union all", "union"],
                 ["jeden przebieg", "jedno przejście", "raz", "skan"],
                 ["rollup", "cube", "zbiór grup", "zbiory grup"],
             ]),
             solution=(
                 'Użyj `GROUP BY GROUPING SETS ((kraj, rok), (kraj), (rok), ())`. '
                 'W przeciwieństwie do `UNION ALL` czterech zapytań to jedno przejście '
                 'po danych (jeden skan), a nie cztery. `ROLLUP (kraj, rok)` dałby '
                 'hierarchię (kraj,rok) → (kraj) → (), ale nie da poziomu „tylko rok”, '
                 'dlatego tu potrzebne są jawne GROUPING SETS.'
             ),
             expect="""GROUPING SETS z czterema zbiorami; jedno przejście vs cztery w UNION ALL.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rollup, cube, zbiór grup, zbiory grup.""")
]


def fill() -> None:
    register(_T)
