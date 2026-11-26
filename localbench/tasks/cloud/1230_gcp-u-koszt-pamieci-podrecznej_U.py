"""gcp-u-koszt-pamieci-podrecznej — GCP: pamięć podręczna działa, ale rachunek wyższy niż bez niej

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-u-koszt-pamieci-podrecznej", domain="gcp", difficulty=5,
             tags=["statyczna"],
             title="GCP: pamięć podręczna działa, ale rachunek wyższy niż bez niej",
             prompt=(
                 "Po dodaniu warstwy pamięci podręcznej obciążenie bazy spadło, a rachunek "
                 "wzrósł. Wyjaśnij, gdzie powstały koszty i jak ocenić, czy warstwa się opłaca."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ruch", "transfer", "egress", "wyjści", "wyjsci", "sieć", "siec", "między stref"],
                 ["trafien", "hit rate", "trafność", "trafnosc", "chybien", "miss", "skuteczn"],
                 ["rozmiar", "pamięc", "pamiec", "pojemnośc", "pojemnosc", "nadmiarow", "rezerwacj"],
                 ["wygasa", "ttl", "unieważnien", "uniewaznien", "invalidacj", "świeżoś", "swiezos"],
                 ["model", "trafn", "koszt jednostkow", "porównan", "porownan", "opłacaln", "oplacaln", "zwrot"],
             ]),
             solution=(
                 "Koszty zwykle powstają w trzech miejscach. (1) RUCH SIECIOWY MIĘDZY STREFAMI "
                 "i TRANSFER WYJŚCIOWY: jeśli pamięć leży w innej strefie niż usługa, każde "
                 "trafienie płaci za EGRESS — a przy dużym wolumenie to więcej niż oszczędność "
                 "na bazie. (2) POJEMNOŚĆ: instancja z NADMIAROWĄ PAMIĘCIĄ albo REZERWACJA "
                 "liczona na szczyt, którego nigdy nie ma. (3) CHYBIENIA: przy niskiej "
                 "TRAFNOŚCI (hit rate) płacisz za warstwę, a i tak idziesz do bazy — warto "
                 "sprawdzić, czy klucze i TTL nie powodują ciągłego WYGASANIA. Ocena opłacalności "
                 "wymaga MODELU: koszt jednostkowy odczytu z bazy razy liczba odczytów "
                 "unikniętych, PORÓWNANY z kosztem warstwy i transferu. Bez tego zestawienia "
                 "„baza mniej obciążona” nie znaczy „taniej”. Zasada: kolokacja ze strefą "
                 "usługi, rozmiar według trafności, nie według szczytu."
             ),
             expect="Egress między strefami, nadmiarowa pojemność, niska trafność; porównanie kosztu jednostkowego.")
]


def fill() -> None:
    register(_T)
