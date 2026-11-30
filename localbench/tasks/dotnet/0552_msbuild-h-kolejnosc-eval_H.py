# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=msbuild-h-kolejnosc-eval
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
"""msbuild-h-kolejnosc-eval — MSBuild: właściwość ma inną wartość, niż wynika z pliku

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-h-kolejnosc-eval", domain="msbuild", level=4,
             tags=["edge", "statyczna"],
             title="MSBuild: właściwość ma inną wartość, niż wynika z pliku",
             prompt=(
                 "W pliku projektu właściwość jest ustawiona na konkretną wartość, a podczas "
                 "budowania przyjmuje inną. Wyjaśnij, w jakiej kolejności czytane są definicje, "
                 "i jak sprawdzić, skąd pochodzi wartość."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["import", "importowan", "włączan", "wlaczan", "dołączan", "dolaczan", "kolejnośc", "kolejnosc"],
                 ["nadpisan", "nadpisuj", "późniejsz", "pozniejsz", "wygrywa", "ostatni"],
                 ["obraz", "diagnostyk", "dziennik", "log", "szczegółow", "szczegolow", "verbos"],
                 ["katalog", "wyżej", "wyzej", "nadrzędn", "nadrzedn", "dziedzicz", "wspóln", "wspoln"],
             ]),
             solution=(
                 "Plik jest czytany liniowo, a IMPORTY włączają kolejne pliki w miejscu "
                 "wystąpienia, więc definicja PÓŹNIEJSZA NADPISUJE wcześniejszą — także ta z "
                 "pliku wspólnego w katalogu WYŻEJ, jeśli jest importowany po tobie. Dlatego "
                 "wartość „z pliku” bywa przesłonięta. Jak sprawdzić: uruchomić budowanie z "
                 "pełnym DZIENNIKIEM diagnostycznym — pokazuje, gdzie i jaka wartość została "
                 "przypisana; dodatkowo wypisać wartość w celu diagnostycznym. Praktyka: "
                 "ustawienia globalne w plikach dziedziczonych z KATALOGU NADRZĘDNEGO, a lokalne "
                 "tylko nadpisania z komentarzem, dlaczego."
             ),
             expect="Importy włączane w miejscu, późniejsze nadpisują; dziennik diagnostyczny i pliki z katalogu wyżej.")
]


def fill() -> None:
    register(_T)
