# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-h-konfiguracja-warunkowa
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
"""msbuild-h-konfiguracja-warunkowa — MSBuild: pliki wychodzą w złym katalogu po zmianie konfiguracji

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-h-konfiguracja-warunkowa", domain="msbuild", level=4,
             tags=["edge", "statyczna"],
             title="MSBuild: pliki wychodzą w złym katalogu po zmianie konfiguracji",
             prompt=(
                 "Projekt buduje się poprawnie w jednym trybie, a w innym wynik trafia do "
                 "niewłaściwego miejsca. Wyjaśnij, gdzie zwykle leży przyczyna, i jak to "
                 "uporządkować."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["warunk", "condition", "konfiguracj", "debug", "release", "if"],
                 ["ścieżk", "sciezk", "katalog", "wyjści", "wyjsci", "output", "artyfakt"],
                 ["właściwośc", "wlasciwosc", "property", "zmienn", "wynik", "pochodn", "złożon", "zlozon"],
                 ["jedno miejsce", "jednym miejscu", "wspóln", "wspoln", "powielon", "duplikacj", "rozjazd", "ryzyko"],
             ]),
             solution=(
                 "Przyczyna bywa dwojaka: (1) WARUNEK obejmuje tylko jedną KONFIGURACJĘ, więc w "
                 "drugiej ścieżka zostaje domyślna; (2) ŚCIEŻKA WYJŚCIOWA jest budowana z "
                 "WŁAŚCIWOŚCI, która w jednej konfiguracji jest ustawiona, a w drugiej pusta — "
                 "sklejenie daje katalog nieoczekiwany. Uporządkowanie: wyliczać ścieżki w "
                 "JEDNYM miejscu z jawnych składników, unikać WARUNKÓW rozsianych po plikach, a "
                 "wartości zależne od konfiguracji definiować razem, obok siebie. Dodatkowo "
                 "warto wypisać wynikową ścieżkę w dzienniku, bo POWIELONA definicja w dwóch "
                 "plikach to niemal gwarantowany ROZJAZD przy następnej zmianie."
             ),
             expect="Warunek pokrywa jedną konfigurację albo właściwość jest pusta; liczyć ścieżki w jednym miejscu.")
]


def fill() -> None:
    register(_T)
