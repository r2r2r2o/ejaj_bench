# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-h-build-wolny
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""androidsdk-h-build-wolny — Android SDK: build trwa coraz dłużej

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-h-build-wolny", domain="androidsdk", level=4,
             tags=["edge", "statyczna"],
             title="Android SDK: build trwa coraz dłużej",
             prompt=(
                 "Czas budowania projektu rósł z każdym miesiącem. Podaj, co sprawdzić i jakie "
                 "mechanizmy mają to skrócić."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["cache", "podręczn", "podreczn", "bufor"],
                 ["konfiguracj", "configuration", "cache konfiguracj", "cache budowania"],
                 ["daemon", "demon", "jvm", "heap", "pamięć dla"],
                 ["inkrementaln", "incrementaln", "przyrostow"],
                 ["profil", "scan", "build scan", "raport", "pomiar"],
             ]),
             solution=(
                 "Najpierw POMIAR — BUILD SCAN/raport pokazuje, które zadania dominują. Typowe "
                 "przyczyny i naprawy: CACHE KONFIGURACJI i CACHE BUDOWANIA (configuration cache, "
                 "build cache) zamiast przeliczania wszystkiego; poprawnie ustawiony DAEMON JVM z "
                 "odpowiednim HEAP; pełne wykorzystanie kompilacji INKREMENTALNEJ (stałe "
                 "adnotacje, unikanie tasków, które zawsze są nieaktualne); ograniczenie liczby "
                 "wariantów produktu, bo każdy mnoży pracę."
             ),
             expect="Build scan, cache konfiguracji i budowania, daemon/heap, inkrementalność.")
]


def fill() -> None:
    register(_T)
