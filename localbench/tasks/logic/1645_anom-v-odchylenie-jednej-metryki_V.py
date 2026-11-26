"""anom-v-odchylenie-jednej-metryki — Anomalie: jedna metryka szaleje, reszta milczy (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-v-odchylenie-jednej-metryki", domain="anomalie",
             difficulty=4,
             title="Anomalie: jedna metryka szaleje, reszta milczy (V)",
             prompt=(
                 "Detektor multimetryczny zgłasza anomalię na jednej metryce (odsetek błędów "
                 "wzrósł z 0,1% do 0,4%), a wszystkie powiązane metryki są w normie: czas "
                 "odpowiedzi bez zmian, ruch bez zmian, liczba żądań bez zmian. Zespół chce "
                 "podnieść próg. Co trzeba sprawdzić, zanim to zrobi?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["mianownik", "mianownik", "licznik", "liczebnoś", "liczebnos", "mało próbek",
                  "malo probek", "mała prób", "mala prob"],
                 ["próbkowan", "probkowan", "agregacj", "zliczan", "licznik", "licznik"],
                 ["błąd pomiaru", "blad pomiaru", "strument", "instrumentacj", "definicj",
                  "zmiana definicj", "zmiana definicji"],
                 ["klient", "retry", "ponowieni", "ponowien", "jedno żądanie", "jedno zadanie"],
                 ["potwierdź", "potwierdz", "sprawdź", "sprawdz", "zanim", "nie podnoś",
                  "nie podnos"],
             ]),
             solution=(
                 "Zanim podniesiesz próg, sprawdź, czy 0,4% to nie artefakt MIANOWNIKA. "
                 "Odsetek błędów to ILORAZ dwóch LICZB: jeśli w oknie było tylko 250 żądań, to "
                 "wzrost z 0,1% do 0,4% oznacza przejście z „0 lub 1 błąd” na „1 błąd” — "
                 "pojedyncze zdarzenie, a nie trend. MAŁA PRÓBA daje ogromną wariancję, a progi "
                 "procentowe na niej kłamią; przy liczeniu z LICZNIKÓW trzeba patrzeć na "
                 "LICZNOŚĆ, nie tylko na wartość. Druga możliwość: zmiana DEFINICJI albo "
                 "INSTRUMENTACJI — nowa wersja aplikacji zaczęła zaliczać do błędów coś, co "
                 "wcześniej nie było błędem (np. odrzucone RETRY klienta), albo AGREGACJA "
                 "przełączyła się na inne okno. Trzecia: to prawdziwy, ale wąski problem — "
                 "błędy rosną, a czas odpowiedzi nie, bo odrzucenie następuje NATYCHMIAST "
                 "(walidacja, autoryzacja, rate limit), więc nie zdąża wpłynąć na czasy; wtedy "
                 "brak zmian w innych metrykach jest OCZEKIWANY, a nie uspokajający. Co zrobić: "
                 "sprawdzić LICZNIK i MIANOWNIK (ile błędów, ile żądań), porównać DEFINICJĘ "
                 "błędu między wersjami, zobaczyć rozkład w dłuższym oknie i po endpointach, i "
                 "dopiero POTWIERDZIĆ, że to szum — wtedy podnosić próg. Podnoszenie progu "
                 "jako pierwszy odruch to trenowanie siebie, żeby nie widzieć problemów."
             ),
             expect="Sprawdzić mianownik i małą próbę, definicję błędu, natychmiastowe odrzucenia "
                    "i rozkład po endpointach — dopiero potem próg.")
]


def fill() -> None:
    register(_T)
