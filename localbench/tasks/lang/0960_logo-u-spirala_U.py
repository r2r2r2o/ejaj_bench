"""logo-u-spirala — Logo: spirala i suma (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-u-spirala", domain="logo", difficulty=5,
             title="Logo: spirala i suma (ultra hard)",
             prompt=(
                 "Program: `make \"d 10  repeat 10 [forward :d right 30 make \"d :d + 10]`\n"
                 "a) Ile boków powstanie i jakie długości?\n"
                 "b) Ile wynosi suma długości wszystkich boków?\n"
                 "c) Ile wynosi łączny obrót i czy figura się zamknie?\n"
                 "d) Dlaczego to nie jest wielokąt foremny?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["10", "dziesięć", "dziesiec"],
                 ["10 do 100", "10, 20, 30", "10 20 30", "100"],
                 ["550", "5 5 0", "suma"],
                 ["300", "nie zamknie", "nie zamyka"],
                 ["nie jest foremn", "różne długości", "rozne dlugosci", "spiral"],
                 ["30 stopni", "30°", "300"],
             ]),
             solution=(
                 'a) 10 boków o długościach 10, 20, 30, …, 100.\n'
                 'b) Suma = 10 + 20 + … + 100 = 10 · (1 + 2 + … + 10) = 10 · 55 = 550.\n'
                 'c) Łączny obrót = 10 × 30° = 300°, czyli MNIEJ niż pełny obrót — '
                 'figura się nie zamknie (powstanie spirala).\n'
                 'd) Wielokąt foremny ma wszystkie boki równe i wszystkie kąty równe; '
                 'tu kąty są równe (30°), ale boki rosną — to spirala, nie wielokąt foremny.'
             ),
             expect="10 boków 10..100; suma 550; obrót 300° → nie zamyka się; boki różne.")
]


def fill() -> None:
    register(_T)
