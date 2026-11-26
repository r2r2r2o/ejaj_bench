"""soap-v-wydajnosc-koperta — SOAP: pobieranie listy trwa sekundy

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-v-wydajnosc-koperta", domain="soap", difficulty=4,
             tags=["statyczna"],
             title="SOAP: pobieranie listy trwa sekundy",
             prompt=(
                 "Jedno wywołanie zwraca listę dziesięciu tysięcy pozycji i trwa kilka sekund; "
                 "interfejs czeka. Wyjaśnij, gdzie powstaje koszt, i podaj sposoby jego "
                 "ograniczenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["rozmiar", "wielkośc", "wielkosc", "bajt", "megabajt", "xml", "narzut", "kopert"],
                 ["stronic", "stronicowan", "porcj", "strona", "limit", "zakres", "kolejne porcje"],
                 ["projekcj", "tylko potrzebn", "tylko potrzebne", "pola", "kolumn", "szczupł", "szczupl"],
                 ["bufor", "cache", "pamięc podręczn", "pamiec podreczn", "raz", "wielokrotn", "wielokrotnego"],
                 ["asynchroniczn", "kolejk", "w tle", "przyrost", "przyrostow", "delta", "od przyrost"],
             ]),
             solution=(
                 "Koszt to ROZMIAR: komunikat w XML z KOPERTĄ i powtarzanymi nazwami elementów "
                 "jest wielokrotnie większy niż same dane, a serializacja i deserializacja "
                 "kosztują po obu stronach. Ograniczenia: (1) STRONICOWANIE — zwracać PORCJE i "
                 "pobierać kolejne, zamiast wszystkiego naraz; (2) PROJEKCJA — tylko POTRZEBNE "
                 "POLA, wąski kontrakt dla listy i osobny dla szczegółów; (3) BUFOR po stronie "
                 "usługi dla często powtarzanych zestawień oraz PRZYROSTOWE pobieranie (DELTA/od "
                 "znacznika czasu); (4) przy dużych zbiorach rozważyć pracę ASYNCHRONICZNĄ: "
                 "zlecenie, numer, potem odbiór gotowego wyniku — interfejs nie czeka. Zasada: w "
                 "usługach opartych na komunikatach rozmiar ma większe znaczenie niż w JSON, więc "
                 "kontrakt listy zawsze powinien być stronicowany."
             ),
             expect="Rozmiar XML i serializacja; stronicowanie, projekcja, bufor i przyrost, praca asynchroniczna.")
]


def fill() -> None:
    register(_T)
