# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-u-walidacja-async
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""mvvm-u-walidacja-async — MVVM: walidacja asynchroniczna a stan przycisku (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='mvvm-u-walidacja-async', domain='mvvm',
             level=6,
             tags=['statyczna'],
             title='MVVM: walidacja asynchroniczna a stan przycisku (U)',
             prompt='Formularz sprawdza dostępność nazwy użytkownika zapytaniem do serwera. Przycisk „Zapisz” jest aktywny, zanim odpowiedź dotrze, więc można wysłać niepoprawne dane. Jak to zorganizować?',
             max_tokens=1100,
             evaluator=must_have([
                 ['walidacj', 'walidacja'],
                 ['asynchroniczn', 'async', 'await'],
                 ['canexecute', 'stan', 'przycisk'],
                 ['oczekiwani', 'zakaz', 'zablokuj', 'w toku', 'flaga'],
             ]),
             solution='Walidacja asynchroniczna nie kończy się natychmiast, więc między zmianą pola a odpowiedzią serwera jest okno, w którym stan jest nieznany. Poprawnie: model widoku prowadzi stan „WALIDACJA W TOKU”, a reguła CANEXECUTE zwraca fałsz, dopóki walidacja się nie zakończy i dopóki nie ma wyniku pozytywnego. Po odpowiedzi trzeba podnieść powiadomienie o zmianie możliwości wykonania. Dodatkowo: anulować poprzednie zapytania (żeby odpowiedź na starszą wartość nie nadpisała nowszej) i pokazać użytkownikowi, że trwa sprawdzanie. Serwer i tak musi walidować ponownie — stan z interfejsu nie jest gwarancją. Zasada: ASYNCHRONICZNOŚĆ wprowadza stan pośredni, który musi być jawny w regule dostępności.', expect="""Walidacja asynchroniczna nie kończy się natychmiast, więc między zmianą pola a odpowiedzią serwera jest okno, w którym stan jest nieznany. Poprawnie: model widoku prowadzi stan „WALIDACJA W TOKU”, a reguła CANEXECUTE zwraca fałsz, dopóki walidacja się nie zakończy i dopóki nie ma wyniku pozytywnego. Po odpowiedzi trzeba podnieść powiadomienie o zmianie możliwości wykonania. Dodatkowo: anulować poprzednie zapytania (żeby odpowiedź na starszą wartość nie nadpisała nowszej) i pokazać użytkownikowi, że trwa sprawdzanie. Serwer i tak musi walidować ponownie — stan z interfejsu nie jest gwarancją. Zasada: ASYNCHRONICZNOŚĆ wprowadza stan pośredni, który musi być jawny w regule dostępności.""")
]


def fill() -> None:
    register(_T)
