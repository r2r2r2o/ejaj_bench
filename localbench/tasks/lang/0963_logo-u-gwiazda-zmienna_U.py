"""logo-u-gwiazda-zmienna — Logo: gwiazda z licznikiem i zmienną długości

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="logo-u-gwiazda-zmienna", domain="logo", difficulty=5,
             title="Logo: gwiazda z licznikiem i zmienną długości",
             prompt=(
                 "Napisz program, który rysuje 5 kolejnych boków gwiazdy pięcioramiennej "
                 "(skręt 144°) o rosnących długościach. Użyj zmiennej i policz, ile odcinków "
                 "powstanie. Wyjaśnij w komentarzu, czy żółw wróci dokładnie do punktu "
                 "startu i dlaczego."
             ),
             max_tokens=1350,
             # F0455: przy STAŁYM skręcie 144° i rosnących bokach powrót do startu
             # jest niemożliwy (domknięcie pentagramu wymaga równych boków) —
             # stara grupa premiowała obietnicę „wraca do punktu startu”.
             # Obietnica powrotu to błędna teza (strażnik chroni „NIE wróci”).
             evaluator=reject_specific_claim(must_have([
                 ["repeat 5", "5 ["],
                 ["make", "set"],
                 ["rt 144", "right 144", "144"],
                 ["fd :", "forward :", "fd :d"],
                 ["5", "pięć"],
                 ["nie wróci", "nie wraca", "nie domyka", "nie domknie",
                  "nie zamyka", "niemożliw", "rzut", "wypadkowa", "nierówne",
                  "nierowne", "różne długości", "rozne dlugosci"],
             ]), [r"wraca do punktu startu", r"wroci do punktu startu",
                   r"wraca do startu", r"wroci do startu",
                   r"figura domknieta", r"gwiazda domknieta", r"domyka sie",
                   r"punkt startu osiagalny", r"zamknieta",
                   r"wraca dokladnie do punktu startu"]),
             solution=(
                 "make \"d 50\n"
                 "repeat 5 [\n"
                 "  fd :d\n"
                 "  rt 144\n"
                 "  make \"d :d + 10\n"
                 "]\n\n"
                 "; Powstanie 5 odcinków (repeat 5). Żółw NIE WRÓCI do punktu startu:\n"
                 "; przy stałym skręcie 144° domknięcie wymaga równych boków (symetria\n"
                 "; pentagramu), a rosnące długości dają niezerową wypadkową — rzut sumy\n"
                 "; wektorów na kierunek pierwszego boku nie znika. Odpowiedź: 5 odcinków."
             ),
             expect="repeat 5, rt 144, zmienna :d; 5 odcinków.")
]


def fill() -> None:
    register(_T)
