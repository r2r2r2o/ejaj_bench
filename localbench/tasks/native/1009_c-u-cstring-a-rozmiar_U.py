# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=c-u-cstring-a-rozmiar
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""c-u-cstring-a-rozmiar — C: `sizeof` tablicy w funkcji (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='c-u-cstring-a-rozmiar', domain='c',
             level=6,
             tags=[],
             title='C: `sizeof` tablicy w funkcji (U)',
             prompt='Funkcja dostaje tablicę jako parametr i liczy jej rozmiar, ale zawsze dostaje rozmiar wskaźnika. Co dokładnie się dzieje i jakie są dwa poprawne rozwiązania?',
             max_tokens=1100,
             evaluator=must_have([
                 ['int *t', 'w formie wskaźnik', 'w formie wskaznik', 'utracona'],
                 ['sizeof daje rozmiar wskaźnika', 'rozmiar wskaźnika', 'osobno'],
                 ['strlen', 'przekazywać wskaźnik', 'przekazywac wskaznik', 'struktur'],
                 ['jawnie jako parametr', 'przekazać rozmiar', 'przekazac rozmiar', 'jest błędem'],
             ]),
             solution='Parametr tablicowy w C to W FORMIE wskaźnik: zapis `int t[]` jest tłumaczony na `int *t`, więc SIZEOF daje rozmiar WSKAŹNIKA (4 albo 8 bajtów), a nie całej tablicy — informacja o rozmiarze została utracona przy wywołaniu. Dwa poprawne rozwiązania: (1) przekazać ROZMIAR JAWNIE jako parametr (`f(t, n)`), co jest najprostsze i przenośne; (2) użyć STRUKTURY albo makra, które zna rozmiar, albo przekazywać wskaźnik na tablicę (`int (*t)[N]`). Osobny wariant: dla NAPISÓW używa się strlen, ale to działa tylko dla zakończonych zerem. Zasada: długość tablicy i liczba elementów muszą być przekazywane osobno; próba policzenia ich przez sizeof w środku funkcji jest błędem, który „działa” tylko w miejscu deklaracji.', expect="""Parametr tablicowy w C to W FORMIE wskaźnik: zapis `int t[]` jest tłumaczony na `int *t`, więc SIZEOF daje rozmiar WSKAŹNIKA (4 albo 8 bajtów), a nie całej tablicy — informacja o rozmiarze została utracona przy wywołaniu. Dwa poprawne rozwiązania: (1) przekazać ROZMIAR JAWNIE jako parametr (`f(t, n)`), co jest najprostsze i przenośne; (2) użyć STRUKTURY albo makra, które zna rozmiar, albo przekazywać wskaźnik na tablicę (`int (*t)[N]`). Osobny wariant: dla NAPISÓW używa się strlen, ale to działa tylko dla zakończonych zerem. Zasada: długość tablicy i liczba elementów muszą być przekazywane osobno; próba policzenia ich przez sizeof w środku funkcji jest błędem, który „działa” tylko w miejscu deklaracji.""")
]


def fill() -> None:
    register(_T)
