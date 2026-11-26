"""wzorce-falszywy-wzorzec — Wykrywanie wzorców: kiedy wzorzec jest przypadkiem (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-falszywy-wzorzec", domain="wzorce", difficulty=5,
             title="Wykrywanie wzorców: kiedy wzorzec jest przypadkiem (ekstremalne)",
             prompt=("W 20 kolejnych rzutach monetą wypadło: O O R R O R R R O O R O R R O R R O R R "
                     "(O=orzeł, R=reszka). Kolega mówi: „Widać wyraźny wzorzec, co drugi to reszka, "
                     "moneta jest tendencyjna”. Podaj dwa powody, dla których to nadinterpretacja, "
                     "i wyjaśnij rolę wielokrotnego testowania."),
             max_tokens=600,
             evaluator=must_have([
                 [["przypadk", "losow", "losowy"]],
                 # „20" jest w treści (20 rzutów) — wymagamy OCENY, że próba jest za mała
                 [["krotk", "krótk", "mala prob", "mała próba", "za malo", "za mało",
                   "zbyt malo", "zbyt mało", "20 rzutow to", "20 rzutów to", "malo danych"]],
                 [["wielokrotn", "wielu test", "wielu porownan", "wielu porównań", "multiple",
                   "testowan", "testowań", "szukanie wzorc"]],
                 [["p-value", "istotnos", "istotność", "probabilit", "prawdopodobienstw",
                   "prawdopodobieństw"]],
             ]),
             expect="1) Wzorzec może być czystym przypadkiem — przy 2^20 możliwych ciągów zawsze "
                    "znajdziemy jakiś „ładny” fragment. 2) W tej krótkiej próbie 12 reszek z 20 "
                    "nie daje mocnych dowodów tendencyjności; moc testu zależy od wielkości efektu. "
                    "3) Szukanie wzorca PO zobaczeniu danych to "
                    "wielokrotne testowanie — trzeba by z góry ustalić hipotezę i policzyć p-value "
                    "z poprawką na liczbę porównań (Bonferroni).",
             solution="(1) Krótka próba (20 rzutów) — taki „wzorzec” łatwo wyjdzie przypadkiem. "
                      "(2) Wzorzec dostrzeżony po fakcie to wielokrotne testowanie: przeglądając "
                      "wiele fragmentów, zawsze coś „pasi”. Bez z góry postawionej hipotezy i "
                      "p-value z poprawką na liczbę porównań to nadinterpretacja.")
]


def fill() -> None:
    register(_T)
