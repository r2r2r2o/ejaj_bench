"""prog-u-hash-i-degeneracja — Programowanie: słownik zwalnia zależnie od danych (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="prog-u-hash-i-degeneracja", domain="programowanie", difficulty=5,
             tags=["edge"],
             title="Programowanie: słownik zwalnia zależnie od danych (U)",
             prompt=(
                 "Funkcja skrótu dla kluczy tekstowych zwraca resztę z dzielenia przez 1000. Przy "
                 "danych testowych wszystko działa szybko, a przy danych z produkcji program "
                 "mieli. Wyjaśnij, co się stało, i jak naprawić to tak, żeby nie dało się tego "
                 "wywołać celowo."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["kolizj", "kolizji", "kolizjami"],
                 ["łańcuch", "lancuch", "list", "jeden kubełek", "jeden kubel", "ta sama wartość", "ta sama wartosc"],
                 ["o(n)", "liniow", "kwadratow", "degeneracj"],
                 ["lawinow", "avalanche", "rozproszen", "rozproszenia", "bit", "mieszan", "mieszają",
                  "mieszaj", "reszta z dzielenia"],
                 ["atak", "celow", "solen", "sól", "sol", "randomizacj", "randomizacj", "siphash", "wymusz"],
             ]),
             solution=(
                 "Funkcja zwraca tylko tysiąc różnych wartości, a dane z produkcji mają tysiące "
                 "kluczy — więc klucze trafiają do tych samych KUBEŁKÓW, a każdy kubełek to "
                 "ŁAŃCUCH (LISTA). Wyszukiwanie przestaje być stałe i staje się O(n) w obrębie "
                 "łańcucha — to DEGENERACJA tablicy mieszającej do listy. Przy danych, które "
                 "celowo mają tę samą resztę, dochodzi do KOLIZJI i złożoność rośnie do "
                 "KWADRATOWEJ: klasyczny atak "
                 "odmowy usługi przez HASH COLLISION (wystarczy policzyć tysiąc kluczy). Naprawa "
                 "wielowarstwowa: (1) funkcja o dobrym ROZPROSZENIU, z efektem LAWINOWYM i "
                 "mieszaniem wszystkich BITÓW, a nie resztą z dzielenia; (2) ROZMIAR tablicy "
                 "rosnący z liczbą elementów i zmieniany przy przekroczeniu progu wypełnienia; "
                 "(3) dla danych od nieufnego użytkownika — klucz SOLNY (sól) albo randomizacja "
                 "ziarna (`SipHash`), żeby ATAK nie dał się przygotować z góry. Ważne: sama "
                 "zmiana rozmiaru tablicy nie wystarczy, jeśli funkcja nadal zwraca tysiąc wartości."
             ),
             expect="Tysiąc wartości → kolizje i łańcuchy, degeneracja do O(n), kwadrat przy ataku; "
                    "lepsze rozproszenie, solenie/randomizacja, wzrost rozmiaru.")
]


def fill() -> None:
    register(_T)
