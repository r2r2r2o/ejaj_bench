# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=orm-u-sekwencja-a-sesja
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
"""orm-u-sekwencja-a-sesja — ORM: encja w dwóch sesjach i konflikt zapisu (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='orm-u-sekwencja-a-sesja', domain='orm',
             level=6,
             tags=['statyczna'],
             title='ORM: encja w dwóch sesjach i konflikt zapisu (U)',
             prompt='Dwie sesje pobierają tę samą encję, obie ją zmieniają, druga zapisuje i nadpisuje zmiany pierwszej bez ostrzeżenia. Jak wykryć konflikt i jaki mechanizm go rozwiązuje?',
             max_tokens=1100,
             evaluator=must_have([
                 ['blokada optymistyczna', 'pole wersji', 'znacznik czasu'],
                 ['lost update', 'utraconej aktualizacji', 'współbieżności', 'wspolbieznosci'],
                 ['ostatni zapis wygrywa', 'po cichu', 'nadpisać'],
                 ['ponowić operację', 'ponowic operacje', 'scalić', 'scalic'],
             ]),
             solution='To problem utraconej aktualizacji (LOST UPDATE). Rozwiązaniem jest blokada OPTYMISTYCZNA: do encjI dodaje się pole WERSJI (albo znacznik czasu), a przy zapisie ORM sprawdza, czy wersja w bazie się nie zmieniła — jeśli się zmieniła, zgłasza WYJĄTEK (konflikt współbieżności) zamiast po cichu NADPISAĆ. Aplikacja ma wtedy trzy wyjścia: pokazać użytkownikowi KONFLIKT, PONOWIĆ operację na świeżych danych albo scalić zmiany. Alternatywa to blokada pesymistyczna (zajęcie wiersza na czas transakcji), ale ogranicza współbieżność. Zasada: bez kontroli wersji ostatni zapis wygrywa po cichu, a to jest błąd danych, nie tylko problem interfejsu.', expect="""To problem utraconej aktualizacji (LOST UPDATE). Rozwiązaniem jest blokada OPTYMISTYCZNA: do encjI dodaje się pole WERSJI (albo znacznik czasu), a przy zapisie ORM sprawdza, czy wersja w bazie się nie zmieniła — jeśli się zmieniła, zgłasza WYJĄTEK (konflikt współbieżności) zamiast po cichu NADPISAĆ. Aplikacja ma wtedy trzy wyjścia: pokazać użytkownikowi KONFLIKT, PONOWIĆ operację na świeżych danych albo scalić zmiany. Alternatywa to blokada pesymistyczna (zajęcie wiersza na czas transakcji), ale ogranicza współbieżność. Zasada: bez kontroli wersji ostatni zapis wygrywa po cichu, a to jest błąd danych, nie tylko problem interfejsu.""")
]


def fill() -> None:
    register(_T)
