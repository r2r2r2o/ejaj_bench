# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-timezone
# verifier_kind=consistency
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
"""edge-timezone — Edge case: czas letni i strefy

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="edge-timezone", domain="programowanie", level=4, lang="pl", tags=["edge"],
         title="Edge case: czas letni i strefy",
         prompt=("Dlaczego `datetime(2026, 3, 29, 2, 30)` w strefie Europe/Warsaw jest problematyczny? "
                 "Podaj mechanizm (DST gap/fold) i jedną poprawną praktykę (jak zapisywać czas)."),
         max_tokens=550,
         evaluator=kw([("gap", ["nie istnieje", "luka", "gap", "przeskok", "2:00", "3:00"]),
                       ("fold", ["fold", "powtarza", "ambiguous", "niejednoznacz"]),
                       ("praktyka", ["utc", "aware", "timezone", "zoneinfo", "stref"])]),
         expect="W nocy 29.03.2026 zegar przeskakuje z 2:00 na 3:00 — ta godzina nie istnieje (gap), a jesienią "
                "powtarza się (fold). Praktyka: przechowuj czas w UTC jako aware datetime (`zoneinfo`), "
                "konwertuj na lokalny tylko do wyświetlania.")
]


def fill() -> None:
    register(_T)
