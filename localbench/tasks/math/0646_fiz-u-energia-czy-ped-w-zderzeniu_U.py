"""fiz-u-energia-czy-ped-w-zderzeniu — Fizyka: zderzenie, w którym energia znika (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-u-energia-czy-ped-w-zderzeniu", domain="fizyka",
             difficulty=5,
             title="Fizyka: zderzenie, w którym energia znika (U)",
             prompt=(
                 "Dwa identyczne wózki jadą naprzeciw siebie, każdy z prędkością 3 m/s, i "
                 "zderzają się zlepiając. Po zderzeniu stoją. Pęd przed zderzeniem był zerowy "
                 "i po też — więc pęd się zachował. Energia kinetyczna przed zderzeniem wynosiła "
                 "18 J, a po jest 0. Student mówi, że zasada zachowania energii została złamana. "
                 "Wyjaśnij, co się stało z energią, i wskaż, dlaczego nie każdy proces "
                 "zachowuje jedno i drugie."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["odkształcen", "odksztalcen", "deformacj", "trwale", "trwałe", "trwale"],
                 ["ciepł", "ciepl", "temperatur", "drgania", "drgań", "drgan", "dźwięk", "dzwiek"],
                 ["energia wewnętrzn", "energia wewnetrzn", "mechaniczna", "rozproszen",
                  "rozproszon"],
                 ["zachowan", "zachowuj", "zachowany"],
                 ["pęd", "ped", "pędy", "pedy"],
             ]),
             solution=(
                 "Nic nie zniknęło: energia kinetyczna ZAMINIŁA się w energię WEWNĘTRZNĄ — "
                 "ODKSZTAŁCENIE TRWAŁE (zgięte elementy, wgniecenia), CIEPŁO, DRGANIA i DŹWIĘK. "
                 "Energia mechaniczna nie była ZACHOWANA, bo zderzenie jest NIEsprężyste: część "
                 "pracy poszła na odkształcenia plastyczne, których nie da się odzyskać. Zasada "
                 "zachowania ENERGII obowiązuje nadal — jest tylko inna: energia całkowita "
                 "(kinetyczna + wewnętrzna + inne) się zgadza, natomiast suma energii "
                 "mechanicznej już nie. PĘD jest zachowany, bo nie działają siły zewnętrzne, a "
                 "siły wewnętrzne działają parami — i to jest reguła niezależna od rodzaju "
                 "zderzenia. Stąd odpowiedź na pytanie ogólne: PĘD zachowuje się w każdym "
                 "zderzeniu (sprężystym i nie), a energia KINETYCZNA tylko w sprężystym, gdzie "
                 "nie ma strat mechanicznych. Tutaj akurat przed i po pęd wynosi zero, więc "
                 "zachowanie pędu jest trywialne (zero = zero), ale formalnie spełnione. "
                 "Warto dodać: energia 18 J to suma dla obu wózków (po 9 J), a „zlepienie” "
                 "oznacza całkowicie niesprężyste — maksymalną stratę energii dopuszczalną "
                 "przez zachowanie pędu."
             ),
             expect="Energia poszła w odkształcenia trwałe, ciepło, drgania i dźwięk; pęd zachowany "
                    "zawsze, energia kinetyczna tylko w sprężystym.")
]


def fill() -> None:
    register(_T)
