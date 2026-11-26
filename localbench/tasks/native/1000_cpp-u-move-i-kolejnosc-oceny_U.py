"""cpp-u-move-i-kolejnosc-oceny — C++: std::move w wywołaniu i pusta zmienna (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-u-move-i-kolejnosc-oceny", domain="cpp",
             difficulty=5,
             title="C++: std::move w wywołaniu i pusta zmienna (U)",
             prompt=(
                 "Kod: `auto r = f(std::move(a), g(a));` — po wywołaniu `a` jest pusta, a "
                 "wynik bywa różny na różnych kompilatorach. Funkcja `f` przyjmuje dwa "
                 "parametry, `g` używa `a`. Student twierdzi, że `std::move` nic nie robi, "
                 "tylko „pozwala się przenieść”. Wyjaśnij, dlaczego wynik jest nieokreślony "
                 "i jak to poprawić."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["kolejność", "kolejnosc", "kolejności", "kolejnosci", "argumentów", "argumentow"],
                 ["nieokreślon", "nieokreslon", "unspecified", "niezdefiniowan", "undefined"],
                 ["rvalue", "r-wartoś", "przeniesien", "przenosz", "move"],
                 ["nie na to samo", "jedno wywołanie", "osobn", "zmienn", "przed wywołaniem",
                  "przed wywolaniem"],
                 ["kolejność oceny", "kolejnosc oceny", "kolejności oceny", "sekwencj", "sekwencji"],
             ]),
             solution=(
                 "Dwie rzeczy naraz. Po pierwsze, `std::move` NIE PRZENOSI — to rzutowanie do "
                 "rvalue, które tylko UMOŻLIWIA wybór konstruktora przenoszącego; faktyczne "
                 "przeniesienie robi konstruktor/przypisanie, a to znaczy, że obiekt może "
                 "zostać opróżniony już w momencie przekazania argumentu. Po drugie — i to jest "
                 "przyczyna zmienności — KOLEJNOŚĆ OCENY (SEKWENCJI) ARGUMENTÓW funkcji jest "
                 "NIEOKREŚLONA (unspecified, a nie niezdefiniowana/undefined): kompilator może "
                 "wołać `g(a)` przed albo po przekazaniu `std::move(a)`. Jeśli `g(a)` pójdzie "
                 "DRUGI, dostanie już PRZENOSZONY obiekt w stanie po PRZENIESIENIU (MOVE z "
                 "`a`), więc wynik zależy od KOLEJNOŚCI, a ta nie jest gwarantowana. Stąd różne "
                 "wyniki na różnych kompilatorach mimo poprawnej kompilacji. Zastrzeżenie: bez "
                 "SYGNATUR `f` i typu `a` nie wiadomo, czy przeniesienie w ogóle się dokona — "
                 "samo `std::move` to tylko RVALUE-cast, a przeniesiony obiekt standardowy jest "
                 "ważny, ale zwykle nie musi być pusty. Poprawki: "
                 "(1) nie używać tej samej ZMIENNEJ dwa razy w JEDNYM WYWOŁANIU, gdy jedno z "
                 "użyć ją PRZENOSI — wykonać `g(a)` jako OSOBNE wywołanie PRZED WYWOŁANIEM `f` "
                 "(osobna zmienna na wynik) i wynik podać do `f`; "
                 "(2) jeśli przeniesienie ma być jawne, przenosić dopiero w OSOBNYM kroku, po "
                 "wszystkich odczytach, i traktować przenoszony obiekt jako „nieużywany dalej”. "
                 "Od C++17 część przypadków została uporządkowana (KOLEJNOŚĆ OCENY przy "
                 "inicjalizacji listą jest lewostronna), ale w klasycznym wywołaniu funkcji "
                 "nadal nie ma gwarancji. Reguła ogólna: przenoszenie w środku wyrażenia to "
                 "zawsze ryzyko — przenosić na końcu, po policzeniu wszystkiego."
             ),
             expect="Kolejność oceny argumentów jest nieokreślona, a move opróżnia obiekt; "
                    "rozdzielić na osobne wywołania, przenosić na końcu.")
]


def fill() -> None:
    register(_T)
