"""pbi-h-tabela-kalendarza — Power BI: funkcje czasu zwracają dziwne wyniki

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="pbi-h-tabela-kalendarza", domain="powerbi", difficulty=3,
             tags=["edge", "statyczna"],
             title="Power BI: funkcje czasu zwracają dziwne wyniki",
             prompt=(
                 "Funkcje okresów działają niekonsekwentnie: raz liczą poprawnie, raz zwracają "
                 "puste albo zawyżone wartości. Wyjaśnij, jakiego elementu brakuje w modelu."
             ),
             max_tokens=600,
             # F0523: oznaczenie wymagane w KLASYCZNYM time intelligence
             # (tryby kalendarzowe rządzą się inaczej); powtórzone daty
             # unieważniają klucz tabeli dat.
             evaluator=reject_specific_claim(must_have([
                 ["kalendarz", "tabela dat", "wymiar czas", "ciągł", "ciagl", "bez luk"],
                 ["klasyczn", "classic", "tryb", "mode", "oznaczon", "mark"],
                 ["rok", "miesiąc", "miesiac", "kwartał", "kwartal", "dzień", "dzien", "kolumn"],
                 ["duplikat", "powtórzon", "powtorzon", "unikaln", "luka", "brak dat", "zakres",
                  "unieważnia", "uniewaznia", "klucz"],
                 ["relacj", "związan", "zwiazan", "powiązan", "powiazan", "fakt"],
             ]), ["zawsze wymaga oznaczenia", "zawsze trzeba oznaczyc",
                   "wiersze mnozone", "mnozenie wierszy", "wynik bywa zawyzony"]),
             solution=(
                 "Funkcje okresów wymagają TABELI DAT (wymiaru czasu), CIĄGŁEJ i bez LUK, z "
                 "kolumnami ROK, MIESIĄC, KWARTAŁ, DZIEŃ, i powiązanej RELACJĄ z tabelami "
                 "faktów po dacie. W KLASYCZNYM time intelligence tabelę trzeba OZNACZYĆ jako "
                 "tabelę dat — bez oznaczenia silnik nie wie, po czym nawigować; tryby "
                 "kalendarzowe mają własne zasady. Przy LUKACH okresy liczą się niepoprawnie; "
                 "POWTÓRZONE wartości UNIEWAŻNIAJĄ klucz tabeli dat (to błąd klucza, nie "
                 "reguła duplikacji). Tabelę dat buduje się raz i podłącza do "
                 "wszystkich faktów, także tych bez transakcji w danym dniu — stąd wymóg "
                 "CIĄGŁOŚCI."
             ),
             expect="Potrzebna ciągła tabela dat oznaczona jako data, bez luk i duplikatów, powiązana z faktami.")
]


def fill() -> None:
    register(_T)
