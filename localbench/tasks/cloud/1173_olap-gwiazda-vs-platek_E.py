# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-gwiazda-vs-platek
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
"""olap-gwiazda-vs-platek — OLAP: schemat gwiazdy vs płatka śniegu

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="olap-gwiazda-vs-platek", domain="olap", level=2, tags=STATIC,
             title="OLAP: schemat gwiazdy vs płatka śniegu",
             prompt=("Czym różni się schemat gwiazdy od płatka śniegu w modelowaniu hurtowni "
                     "danych? Który wybrać i dlaczego?"),
             max_tokens=900,
             evaluator=must_have([["gwiazd", "star"], ["platek", "snowflake", "snieg"],
                                  ["denormaliz", "normaliz", "wymiar", "dimension"]]),
             expect="Gwiazda: jedna tabela faktów + zdenormalizowane wymiary (jeden poziom), mniej "
                    "joinów, szybsze zapytania — domyślny wybór. Płatek śniegu: wymiary "
                    "znormalizowane w hierarchie, mniej redundancji, ale więcej joinów "
                    "i wolniejsze zapytania.")
]


def fill() -> None:
    register(_T)
