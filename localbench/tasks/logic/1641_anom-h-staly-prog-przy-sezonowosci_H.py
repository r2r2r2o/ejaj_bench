"""anom-h-staly-prog-przy-sezonowosci — Anomalie: ten sam próg na zimę i na lato (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-h-staly-prog-przy-sezonowosci", domain="anomalie",
             difficulty=3, tags=["edge"],
             title="Anomalie: ten sam próg na zimę i na lato (H)",
             prompt=(
                 "Alert ustawiono na „więcej niż 1000 zamówień na godzinę”. Zimą wyje prawie "
                 "codziennie wieczorem, latem milczy całkowicie — nawet gdy sprzedaż spada o "
                 "połowę. Zespół twierdzi, że „progi są przecież stałe i obiektywne”. Co jest "
                 "źródłem problemu i co zmienić?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["sezonow", "sezonow", "sezon", "cykl", "okresow"],
                 ["profil", "wzorca dobow", "wzorca tygodniow", "krzyw", "bazow", "baseline",
                  "odniesienia"],
                 ["odchylen", "odchylenie", "dziesiąt", "procent", "procentow", "względn", "wzgledn"],
                 ["oknie", "okna", "godzin", "dzień tygodnia", "dzien tygodnia"],
                 ["próg stały", "progu stałego", "stała wartość", "stała wartosc", "jeden próg",
                  "jeden prog"],
             ]),
             solution=(
                 "Problemem jest PRÓG STAŁY przy danych, które mają silną SEZONOWOŚĆ (CYCL — "
                 "dobowy, tygodniowy i roczny), więc ten sam limit znaczy co innego w różnych "
                 "PORACH DNIA i porach roku. Zimą wieczorny szczyt przekracza 1000, bo o tej "
                 "porze zawsze jest ruch — alarm jest poprawny matematycznie i bezużyteczny "
                 "praktycznie. Latem cały poziom jest niższy, więc spadek o połowę nadal mieści "
                 "się pod 1000 i nic nie wyje, choć to właśnie anomalia. Rozwiązanie: progować "
                 "względem ODNIESIENIA (baseline) liczonego dla tej samej PORY DNIA i DNIA "
                 "TYGODNIA — np. mediana z ostatnich czterech tygodni w tym samym oknie — i "
                 "alarmować na ODCHYLENIE procentowe od tej wartości, a nie na wartość "
                 "bezwzględną. Wtedy 1200 w środę o 20:00 przy typowych 1150 nie jest alarmem, "
                 "a 600 latem przy typowych 900 jest. Dodatkowo warto modelować PROFILE dobowe "
                 "(seria czasowa z komponentem sezonowym) i porównywać resztę, a nie poziom. "
                 "Zdanie „progi są stałe i obiektywne” jest prawdziwe i właśnie dlatego błędne: "
                 "stały próg mierzy porę roku, a nie awarię."
             ),
             expect="Stały próg przy sezonowości: potrzebny profil dobowy/tygodniowy i odchylenie "
                    "względem baseline w tej samej porze.")
]


def fill() -> None:
    register(_T)
