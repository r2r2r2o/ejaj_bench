"""anom-u-dwie-metryki-przeciwne — Anomalie: awaria, której nie widać w żadnej metryce (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-u-dwie-metryki-przeciwne", domain="anomalie", difficulty=5, tags=["edge"],
             title="Anomalie: awaria, której nie widać w żadnej metryce (U)",
             prompt=(
                 "System ma alerty na błędy i na czas odpowiedzi. Wszystkie metryki są zielone, "
                 "a użytkownicy zgłaszają, że połowa zamówień nie dochodzi. Wyjaśnij, jak to "
                 "możliwe, i jak wykrywać takie awarie."
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["brak danych", "brak danych", "nie ma zdarzen", "nie ma zdarzeń", "cisza",
                  "milczenie", "zero", "nie raportuj", "brak wpisów", "brak wpisow"],
                 ["wolumen", "liczba", "liczbe", "liczbę", "wolumen", "przepływ", "przeplyw", "natężen", "natezen"],
                 ["oczekiwan", "odchylen", "odchylen", "anomal", "baseline", "wzorca", "wzorca", "progu", "prog"],
                 ["złot", "zlot", "syntetyczn", "canary", "sonda", "test transakcyj", "prób", "prob"],
                 ["business", "biznesow", "biznes", "konwersj", "zamówien", "zamowien", "sygnał z zewnątrz",
                  "zewnętrzn", "zewnetrzn"],
             ]),
             solution=(
                 "Metryki mierzą to, co zostało ZARAPORTOWANE — a połowa zamówień nie dochodzi "
                 "właśnie dlatego, że ginie PRZED raportowaniem. Klasyczny przypadek: komunikat "
                 "jest odrzucany, zanim trafi do aplikacji (zła konfiguracja kolejki, brak "
                 "uprawnień, filtr) i nie powstaje żadne zdarzenie: BRAK DANYCH wygląda jak "
                 "zdrowie, bo nie ma błędów do policzenia. Metryki błędów i czasu odpowiedzi "
                 "patrzą na ruch, który DOSZEDŁ — spadek WOLUMENU nie jest w nich awarią. "
                 "Wykrywanie: alerty na WOLUMEN i PRZEPŁYW względem OCZEKIWANEGO poziomu "
                 "(baseline, porównanie tydzień do tygodnia, próg dolny), a nie tylko na górne "
                 "granice. Dodatkowo: transakcje SYNTETYCZNE (złoty sygnał, canary, sonda "
                 "wysyłająca testowe zamówienie end-to-end) i sygnały BIZNESOWE z zewnątrz "
                 "(konwersja, liczba zamówień u partnera). Zasada: brak danych to stan do "
                 "wyjaśnienia, nie stan zdrowia — każda metryka potrzebuje też alertu „nie ma "
                 "danych”."
             ),
             expect="Zdarzenia giną przed raportowaniem — brak danych wygląda jak zdrowie; alerty "
                    "na wolumen/baseline, sondy syntetyczne, sygnały biznesowe.")
]


def fill() -> None:
    register(_T)
