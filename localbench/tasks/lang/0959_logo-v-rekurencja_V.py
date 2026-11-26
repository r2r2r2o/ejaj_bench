"""logo-v-rekurencja — Logo: rekurencja i liczba wywołań (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-v-rekurencja", domain="logo", difficulty=4,
             title="Logo: rekurencja i liczba wywołań (very hard)",
             prompt=(
                 "Procedura: `to f :n  if :n > 0 [forward 10 f :n - 1]  end`\n"
                 "Wywołanie: `f 4`.\n"
                 "a) Ile odcinków zostanie narysowanych?\n"
                 "b) Ile razy wywoła się procedura f (łącznie, z pierwszym wywołaniem)?\n"
                 "c) Co się stanie, gdy usuniemy warunek `if`?\n"
                 "d) Jak narysować 4 odcinki bez rekurencji?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["4", "cztery"],
                 ["5", "pięć", "piec"],
                 ["nieskończon", "nieskonczon", "zapętli", "zapetli", "stack overflow", "przepełnieni", "przepelnieni"],
                 ["repeat 4", "repeat", "pętla", "petla"],
                 ["forward 10", "forward"],
             ]),
             solution=(
                 'a) 4 odcinki — dla :n = 4, 3, 2, 1 (przy :n = 0 warunek jest fałszywy).\n'
                 'b) 5 wywołań: f 4, f 3, f 2, f 1, f 0 (ostatnie nic nie rysuje, ale '
                 'się wykonuje i sprawdza warunek).\n'
                 'c) Bez `if` procedura wywołuje się bez końca — :n nigdy nie przestaje '
                 'maleć „w dół”, więc interpreter zapętli się albo przepełni stos.\n'
                 'd) `repeat 4 [forward 10]` — pętla iteracyjna, bez rekurencji.'
             ),
             expect="4 odcinki; 5 wywołań (z f 0); bez if = pętla nieskończona; repeat 4.")
]


def fill() -> None:
    register(_T)
