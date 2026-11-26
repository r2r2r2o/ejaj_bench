"""logo-h-petla-kat — Logo: kąt a liczba boków (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-h-petla-kat", domain="logo", difficulty=3, tags=["edge", "statyczna"],
             title="Logo: kąt a liczba boków (hard)",
             prompt=(
                 "Program: `repeat 8 [forward 50 right 45]`.\n"
                 "a) Jaką figurę narysuje?\n"
                 "b) Ile wynosi suma wszystkich skrętów i dlaczego figura się zamyka?\n"
                 "c) Jak zmienić program, żeby powstał sześciokąt foremny?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["ośmiokąt", "osmio", "ośmiobok"],
                 ["360"],
                 ["8 × 45", "8×45", "osiem skrętów", "osiem skretow", "8 skrętów"],
                 ["60"],
             ]),
             solution=(
                 'a) Ośmiokąt foremny (8 boków).\n'
                 'b) Suma skrętów = 8 × 45° = 360°, czyli pełny obrót — dlatego żółw '
                 'wraca do pozycji wyjściowej i figura się zamyka.\n'
                 'c) Sześciokąt foremny: `repeat 6 [forward 50 right 60]` — skręt '
                 'zewnętrzny 60°, bo 360° / 6 = 60°.'
             ),
             expect="Ośmiokąt foremny; suma 360°; repeat 6 z right 60.")
]


def fill() -> None:
    register(_T)
