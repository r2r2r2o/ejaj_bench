"""wiedza-v-daty — Wiedza: daty, które się myli (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-v-daty", domain="wiedza", difficulty=4,
             title="Wiedza: daty, które się myli (very hard)",
             prompt=(
                 "Podaj dokładne daty i wyjaśnij, dlaczego są mylone:\n"
                 "a) upadek Konstantynopola, b) odkrycie Ameryki przez Kolumba, "
                 "c) wybuch I wojny światowej, d) rewolucja październikowa.\n"
                 "W dwóch przypadkach rok nie zgadza się z nazwą lub z przyjętą datą — "
                 "wskaż które."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["1453"],
                 ["1492"],
                 ["1914"],
                 ["1917"],
                 ["listopad", "listopada", "7 listopada"],
                 ["kalendarz", "juliańsk", "gregoriańsk", "styl", "październik", "pazdziernik"],
             ]),
             solution=(
                 'a) 1453 (29 maja) — upadek Konstantynopola, koniec Cesarstwa Wschodniego.\n'
                 'b) 1492 (12 października) — pierwsza wyprawa Kolumba; sam uważał, że '
                 'dotarł do Indii, stąd „Indianie”.\n'
                 'c) 1914 (28 czerwca zamach w Sarajewie, 28 lipca wypowiedzenie wojny).\n'
                 'd) 1917 — „rewolucja październikowa” odbyła się 25 października '
                 'według KALENDARZA JULIAŃSKIEGO, czyli 7 listopada gregoriańskiego. '
                 'Dwie rozbieżności: (d) nazwa „październikowa” nie zgadza się z datą '
                 'w kalendarzu gregoriańskim, a (b) rok 1492 bywa mylony z 1498 (trzecia '
                 'wyprawa) — tu jednak nazwa się zgadza.'
             ),
             expect="1453, 1492, 1914, 1917 (7 XI greg. = 25 X jul.); rozjazd kalendarzy.")
]


def fill() -> None:
    register(_T)
