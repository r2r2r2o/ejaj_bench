# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mvvm-h-wlasciwosc-wyliczana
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""mvvm-h-wlasciwosc-wyliczana — MVVM: pole podsumowania pokazuje nieaktualną sumę

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-h-wlasciwosc-wyliczana", domain="mvvm", level=4,
             tags=["edge", "statyczna"],
             title="MVVM: pole podsumowania pokazuje nieaktualną sumę",
             prompt=(
                 "Pole z sumą dwóch innych pól nie zmienia się, gdy zmienia się którekolwiek z "
                 "nich. Wyjaśnij, jak powinna działać wartość zależna i czego brakuje."
             ),
             max_tokens=600,
             evaluator=must_have([
                 # B.2s: FAŁSZYWY POZYTYW pełnego punktu. Odpowiedź 20261112-123120
                 # NIEPOPRAWNA MERYTORYCZNIE („suma dwóch pól jest stała… brakuje
                 # przykładu liczbowego" — czyli mówi o x+y=const, a nie o wartości
                 # wyliczanej w MVVM) dostawała 4/4, bo grupy łapały słowa-śmieci:
                 # „zależn" („zmienna niezależna"), „zmian" („zmienia się"),
                 # „zmiennych", „reaguj" („reaguje na zmianę"). Słowo „zmian" było
                 # wręcz w DWÓCH grupach naraz. Teraz grupy wymagają MECHANIZMU MVVM.
                 ["wyliczan", "obliczan", "pochodn", "getter", "computed",
                  "wartość zależna", "wartosc zalezna"],
                 ["powiadomien", "notyfikacj", "sygnał", "sygnal", "event",
                  "propertychanged", "inotify", "raiseproperty"],
                 ["składnik", "skladnik", "źródł", "zrodl", "pola składowe",
                  "pola skladowe", "pole składowe", "pole skladowe", "pól składow",
                  "pol skladow", "wejści", "wejsci", "pole zależne"],
                 ["setter", "ustawiani", "podnies", "reaguj", "nasłuch", "nasluch",
                  "raise", "onproperty"],
             ]),
             solution=(
                 "Wartość zależna powinna być WYLICZANA z pozostałych, a nie przechowywana w "
                 "osobnym polu — wtedy nie może się rozjechać. Ale wyliczenie samo nie wystarcza: "
                 "widok odświeży się tylko wtedy, gdy dostanie POWIADOMIENIE o zmianie. Oznacza "
                 "to, że zmiana któregokolwiek SKŁADNIKA musi wywołać powiadomienie także dla "
                 "pola sumy. Typowe miejsce: w SETTERZE każdego składnika. Drugi wariant błędu: "
                 "pole sumy istnieje jako zwykłe pole i jest przeliczane tylko w jednym miejscu, "
                 "więc każda inna ścieżka zmiany je omija."
             ),
             expect="""Wartość wyliczana zamiast przechowywanej; powiadomienie dla niej przy zmianie każdego składnika.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: setter, ustawiani, podnies, reaguj, nasłuch, nasluch, raise, onproperty.""")
]


def fill() -> None:
    register(_T)
