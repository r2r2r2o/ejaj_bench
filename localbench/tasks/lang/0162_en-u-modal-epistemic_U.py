"""en-u-modal-epistemic — English: epistemic vs deontic modality (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-u-modal-epistemic", domain="angielski", difficulty=5,
             title="English: epistemic vs deontic modality (ultra hard)",
             prompt=(
                 "Trzy zdania używają tego samego czasownika modalnego:\n"
                 "(1) „You ___ have left the door open.” (2) „You ___ leave the door "
                 "open.” (3) „You ___ be tired.” (w każde luki wstaw „must”)\n"
                 "a) Zaklasyfikuj każde odczytanie, używając standardowego dwudzielnego "
                 "podziału w semantyce modalności.\n"
                 "b) Jedno z nich ma dwa możliwe odczytania — które i dlaczego?\n"
                 "c) Jak angielski wyraża przeszłość zdania (1)?\n"
                 "d) Dlaczego „You must have must left” jest niegramatyczne?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["epistemic", "epistemiczn", "wnioskowani", "dedukcj"],
                 ["deontic", "deontyczn", "obowiąz", "obowiaz", "zobowiązani", "zobowiazani"],
                 ["dwuznaczn", "wieloznaczn", "ambiguous", "dwie interpretacj"],
                 ["had to", "przeszł", "przeszl", "past"],
                 ["modal", "modał", "modaln"],
                 ["bezokolicznik", "perfect infinitive", "have +", "nie można dwóch",
                  "nie mozna dwoch", "drugi modal"],
             ]),
             solution=(
                 'a) (1) i (3) są EPISTEMIC (wnioskowanie: „musiałeś zostawić”, '
                 '„musisz być zmęczony” = na pewno jesteś). (2) jest DEONTIC (obowiązek).\n'
                 'b) Zdanie (3) jest dwuznaczne: epistemic (wnioskuję to) albo deontic '
                 '(masz obowiązek być zmęczony — dziwne, ale możliwe jako polecenie).\n'
                 'c) Przeszłość odczytania epistemicznego to „must have left” — '
                 'perfect infinitive (bezokolicznik przeszły), nie forma przeszła modala.\n'
                 'd) Modal nie może być poprzedzony drugim modalem — dlatego nie można '
                 'postawić dwóch kopii, a przeszłość realizuje bezokolicznik „have left”.'
             ),
             expect="Epistemic (1)(3), deontic (2); (3) dwuznaczne; przeszłość = perfect infinitive.")
]


def fill() -> None:
    register(_T)
