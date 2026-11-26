"""wiedza-u-jednostki-pochodne — Wiedza: jednostki pochodne i ich sens (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-u-jednostki-pochodne", domain="wiedza", difficulty=5, tags=["statyczna"],
             title="Wiedza: jednostki pochodne i ich sens (ultra hard)",
             prompt=(
                 'Jak powiązane są jednostki: niuton, dżul i wat? Zilustruj to przykładem podniesienia ciężarka o znanej masie na wysokość jednego metra w różnym czasie.'
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ['kg·m/s', 'kg*m/s', 'siła to'],
                 ['energia', 'praca'],
                 ['moc', 'j/s', 'na sekundę'],
                 ['grawitacj', '9,8', '10 m/s'],
                 ['500', 'przyspieszeni'],
             ]),
             solution=(
                 "NIUTON (N) = kg·m/s² to jednostka SIŁY. DŻUL (J) = N·m to jednostka PRACY i "
                 "energii — siła razy droga. WAT (W) = J/S to MOC, czyli energia na SEKUNDĘ. "
                 "Przykład: podniesienie 50 kg na 1 m to praca ok. 500 J (50 kg × 10 m/s² "
                 "GRAWITACJA × 1 m). Jeśli zrobisz to w 1 SEKUNDĘ, MOC wynosi ok. 500 W — czyli "
                 "ponad pół kilowata."
             ),
             expect="N = kg·m/s² (siła), J = N·m (energia), W = J/s (moc); 50 kg na 1 m ≈ 500 J.")
]


def fill() -> None:
    register(_T)
