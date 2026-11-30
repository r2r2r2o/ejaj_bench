# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-pulapka-session-lifecycle
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""nh-pulapka-session-lifecycle — NHibernate: pułapka długiej sesji i LazyInitializationException

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-pulapka-session-lifecycle", domain="nhibernate", kind="text", level=4,
             tags=["statyczna", "edge"],
             title="NHibernate: pułapka długiej sesji i LazyInitializationException",
             prompt=("Po zakończeniu jednostki pracy odwołanie do kolekcji encji rzuca wyjątek "
                     "związany z leniwym ładowaniem. Wyjaśnij mechanizm, który do tego prowadzi, "
                     "i podaj dwa poprawne rozwiązania: jedno oparte na zasięgu sesji, drugie na "
                     "wcześniejszym pobraniu danych."),
             max_tokens=1000,
             evaluator=must_have([
                 [["lazyinitialization", "lazy initialization", "leniw"]],
                 [["zamkni", "dispose", "poza sesj", "brak sesji", "zamkniet"]],
                 [["dto", "projekcj", "select", "eager", "fetch", "join"]],
                 [["request", "scope", "jedna sesj", "sesja na"]],
             ]),
             expect="Kolekcja jest leniwa — do dociągnięcia potrzebuje otwartej sesji. Po zamknięciu "
                    "sesji proxy nie ma skąd pobrać danych. Rozwiązania: jedna sesja na żądanie HTTP "
                    "(open session in view / scope), albo projekcja do DTO lub Fetch/JoinFetch, "
                    "zanim sesja zostanie zamknięta.",
             solution="LazyInitializationException to leniwe proxy bez sesji: po zamknięciu nie ma "
                      "skąd dociągnąć kolekcji. "
                      "Poprawnie: sesja na czas żądania (scope) albo wcześniejsza projekcja do DTO / "
                      "Fetch z JoinFetch — dane pobrane, zanim sesja się zamknie.")
]


def fill() -> None:
    register(_T)
