# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=nh-v-kryteria-zapytania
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""nh-v-kryteria-zapytania — NHibernate: zapytanie budowane łańcuchem zwraca za mało wyników

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-v-kryteria-zapytania", domain="nhibernate", level=5,
             tags=["statyczna"],
             title="NHibernate: zapytanie budowane łańcuchem zwraca za mało wyników",
             prompt=(
                 "Zapytanie składane warunkowo z kilku kryteriów zwraca mniej wierszy, niż "
                 "oczekiwano; gdy warunek pominięto, wynik się zmienia. Wyjaśnij, na co uważać "
                 "przy budowaniu warunków w takim API."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["koniunkcj", "iloczyn", "and", "wszystkie warunki", "wszystkie naraz", "łączen", "laczen"],
                 ["pominięty", "pominiet", "null", "brak warunku", "nie dodan", "warunkow"],
                 ["grupowan", "nawias", "priorytet", "kolejnośc", "kolejnosc", "albo", "or"],
                 ["buduj", "akumuluj", "łańcuch", "lancuch", "złóż", "zloz", "odczytaj", "wykonaj"],
             ]),
             solution=(
                 "Dwa klasyczne źródła błędów. (1) Warunki dodawane kolejno łączą się "
                 "KONIUNKCJĄ, więc każde DODANIE zawęża wynik; jeśli któryś warunek zostanie "
                 "POMINIĘTY, wynik się POWIĘKSZA i to jest oczekiwane — ale jeśli logika "
                 "zakładała ALBO, trzeba jawnie GRUPOWAĆ warunki w NAWIASACH, bo inaczej "
                 "PRIORYTET operatorów da inny wynik niż zamierzony. (2) Zapytanie jest budowane "
                 "leniwie: musi zostać ZŁOŻONE i WYKONANE, a lista wyników odczytana w granicach "
                 "transakcji. Praktyka: budować warunki w jednej funkcji, dodawać jawnie "
                 "GRUPOWANE bloki dla alternatyw, testować na danych granicznych (zero wyników, "
                 "jeden, wiele) i sprawdzać, czy warunek pusty nie zmienia sensu zapytania."
             ),
             expect="""Warunki łączą się koniunkcją, a pominięty zmienia wynik; grupować alternatywy w nawiasach i wykonywać jawnie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: buduj, akumuluj, łańcuch, lancuch, złóż, zloz, odczytaj, wykonaj.""")
]


def fill() -> None:
    register(_T)
