"""logo-v-dwiesciezny-prostokat — Logo: rekurencyjna spirala z malejącym krokiem

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="logo-v-dwiesciezny-prostokat", domain="logo", difficulty=4,
             title="Logo: rekurencyjna spirala z malejącym krokiem",
             prompt=(
                 "Napisz procedurę `schodki :n :bok`, która dla :n = 0 nic nie rysuje, a dla "
                 ":n > 0 rysuje odcinek i wywołuje się z mniejszym licznikiem oraz zmienionym "
                 "bokiem, za każdym razem skręcając o 90 stopni. Wywołaj ją tak, by powstała "
                 "spirala z 6 odcinków (przy stałym boku powstałby kwadrat, nie spirala)."
             ),
             max_tokens=650,
             # F0455: stały :bok w rekurencji domyka kwadrat po 4 odcinkach i go
             # odtwarza — spirala wymaga zmiany długości boku w każdym wywołaniu.
             # Rekurencja ze stałym bokiem (bez operatora po :bok) to błędna teza.
             evaluator=reject_specific_claim(must_have([
                 ["to schodki", "schodki"],
                 ["if :n > 0", "if 0 < :n", "if :n &gt; 0"],
                 ["schodki :n - 1"],
                 ["rt 90", "right 90"],
                 ["schodki 6", "schodki 6 50", "schodki 6 60", "schodki 6 100"],
                 ["forward :bok", "fd :bok"],
                 [":bok -", ":bok +", ":bok *", ":bok /", "bok - 10", "bok + 10",
                  "make \"bok", "zmniejsz", "skróć", "skroc", "krótszy", "krotszy",
                  "dłuższy", "dluzszy", "maleje", "malej", "rośnie", "rosnie"],
             ]), [r"schodki\s+:n\s*-\s*1\s+:bok(?!\s*[-+*/])"]),
             solution=(
                 "to schodki :n :bok\n"
                 "  if :n > 0 [\n"
                 "    fd :bok\n"
                 "    rt 90\n"
                 "    schodki :n - 1 :bok - 10\n"
                 "  ]\n"
                 "end\n\n"
                 "schodki 6 60"
             ),
             expect="Rekurencja z warunkiem :n > 0, obrót 90, bok maleje o 10 (60..10), wywołanie schodki 6 60.")
]


def fill() -> None:
    register(_T)
