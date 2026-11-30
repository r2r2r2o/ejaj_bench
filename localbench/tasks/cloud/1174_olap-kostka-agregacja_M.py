# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-kostka-agregacja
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
"""olap-kostka-agregacja — OLAP: agregacje i roll-up

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="olap-kostka-agregacja", domain="olap", level=3, tags=STATIC,
             title="OLAP: agregacje i roll-up",
             prompt=("Co to jest operacja roll-up i drill-down w OLAP? Podaj przykład zapytania SQL "
                     "z `GROUP BY ROLLUP`."),
             max_tokens=500,
             evaluator=must_have([["roll-up", "rollup", "roll up"],
                                  ["drill-down", "drilldown", "drill down"],
                                  ["group by", "rollup"]]),
             expect="Roll-up: agregacja w górę hierarchii (miesiąc → kwartał → rok). Drill-down: "
                    "w dół (rok → miesiąc → dzień). SQL: SELECT rok, miesiac, SUM(kwota) "
                    "FROM sprzedaz GROUP BY ROLLUP (rok, miesiac).")
]


def fill() -> None:
    register(_T)
