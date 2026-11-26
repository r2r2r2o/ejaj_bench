"""kt-v-pulapka-leniwy — Kotlin: wartość liczona raz, a zmienia się w czasie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-v-pulapka-leniwy", domain="kotlin", difficulty=4,
             title="Kotlin: wartość liczona raz, a zmienia się w czasie",
             prompt=(
                 "Pole z opóźnionym inicjowaniem zwraca pierwszą obliczoną wartość, także po "
                 "zmianie danych wejściowych. Wyjaśnij, dlaczego tak działa, i jak wybrać "
                 "między dwoma trybami inicjowania w czasie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["raz", "jednokrotn", "zapamięt", "zapamiet", "pierwsz", "cache", "buforuj"],
                 ["wątk", "watek", "thread", "współbieżn", "wspolbiezn", "synchroniczn"],
                 ["przy każdym", "za każdym razem", "od nowa", "ponown", "nie pamięta", "nie zapamiętuje", "nie zapamietuje"],
                 ["delegacj", "delegate", "lazy", "leniw", "getter", "właściwośc", "wlasciwosc"],
             ]),
             solution=(
                 "Inicjowanie LENIWE liczy wartość przy pierwszym użyciu i ZAPAMIĘTUJE ją na "
                 "stałe — to cecha, nie błąd. Dlatego po zmianie danych wejściowych nadal widać "
                 "PIERWSZĄ wartość. Drugi tryb to właściwość z GETTEREM, liczona OD NOWA przy "
                 "każdym odczycie. Wybór: LENIWE dla danych, które są niezmienne po "
                 "zainicjowaniu i drogie (konfiguracja, klient połączenia), getter dla wartości "
                 "zależnych od zmiennego stanu. Sprawa wątków: domyślne leniwe inicjowanie jest "
                 "SYNCHRONIZOWANE (bezpieczne, ale z blokadą); istnieją tryby bez synchronizacji "
                 "dla sytuacji, gdy dostęp jest jednoWĄTKOWY — wtedy trzeba to wiedzieć, bo "
                 "inaczej jest wyścig."
             ),
             expect="Leniwe liczy raz i zapamiętuje; getter liczy od nowa. Domyślnie synchronizowane.")
]


def fill() -> None:
    register(_T)
