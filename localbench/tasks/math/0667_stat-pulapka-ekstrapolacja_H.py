# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-pulapka-ekstrapolacja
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""stat-pulapka-ekstrapolacja — Pułapka: regresja i ekstrapolacja

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="stat-pulapka-ekstrapolacja", domain="statystyka", level=4, lang="pl", tags=["edge"],
         title="Pułapka: regresja i ekstrapolacja",
         prompt=("Model liniowy dopasowany do lat 2015-2025 przewiduje sprzedaż na 2035. Dlaczego wynik bywa "
                 "bezsensowny? Podaj dwa powody i jedno zabezpieczenie."),
         max_tokens=400,
         evaluator=kw([("zakres", ["ekstrapolac", "poza zakres", "zakres", "nie widział", "trend"]),
                       ("nieliniowość", ["nielini", "krzyw", "nasyc", "zmian", "rynek", "sezon"]),
                       ("zabezpieczenie", ["przedział", "przedzial", "walidac", "holdout", "backtest", "ogranicz"])]),
         expect="Ekstrapolacja poza zakres danych jest obciążona (trend może się odwrócić/nasycić), a model liniowy "
                "nie zna struktury rynku. Zabezpieczenie: raportuj przedziały ufności i waliduj poza próbą (backtest), "
                "albo ogranicz horyzont prognozy.")
]


def fill() -> None:
    register(_T)
