"""fiz-u-dzwignia-i-praca — Fizyka: dźwignia zmniejsza siłę, ale nie pracę (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-u-dzwignia-i-praca", domain="fizyka",
             difficulty=5,
             title="Fizyka: dźwignia zmniejsza siłę, ale nie pracę (U)",
             prompt=(
                 "Dźwignia ma ramię siły 1 m i ramię oporu 0,1 m. Student twierdzi, że „dźwignia "
                 "zmniejsza pracę potrzebną do podniesienia ciężaru, bo siła jest mniejsza”. "
                 "Policz siłę, drogę i pracę, i wyjaśnij, co dźwignia naprawdę daje."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["10 razy", "dziesięć razy", "dziesiec razy", "10×", "10 razy"],
                 ["taka sama", "taka sama", "tyle samo", "nie zmienia pracy", "nie zmniejsza pracy",
                  "równa"],
                 ["10 razy większ", "dziesięć razy większ", "dziesiec razy wieksz", "10 razy wieksz",
                  "dłuższ", "dlusz"],
                 ["złot", "zlot", "mnożnik", "mnoznik", "dźwigni", "dzwigni", "dźwignia", "dzwignia"],
             ]),
             solution=(
                 "Siła na ramieniu 1 m jest w stosunku 1 : 0,1 = 10 RAZY mniejsza niż ciężar — "
                 "to prawda. Ale punkt siły musi przejść DROGĘ 10 RAZY WIĘKSZĄ niż ciężar: gdy "
                 "opór podniesie się o 1 cm, ramię siły zakreśli 10 cm. Praca to siła razy droga, "
                 "więc 10 · (1/10) = 1 — PRACA jest TAKA SAMA jak bez dźwigni. To ZŁOTA REGUŁA "
                 "mechaniki: zysk na sile okupiony jest stratą na drodze (i odwrotnie), a iloczyn "
                 "siły i drogi pozostaje niezmieniony, jeśli pominąć tarcie. Dźwignia NIE "
                 "zmniejsza pracy — zmienia jej ROZKŁAD: pozwala działać mniejszą siłą, ale "
                 "dłużej i na większej drodze. Co naprawdę daje: (1) możliwość użycia siły, "
                 "którą dysponujemy (nie da się podnieść 1000 N, ale 100 N już tak), (2) wygodę "
                 "i KIERUNEK działania (ciągniemy w dół, a ciężar jedzie w górę), (3) precyzję "
                 "przy małych ruchach. Dlatego młot, nożyce i wiosło działają „łatwiej”, choć "
                 "energii nie ubywa — a przy tarciu trzeba jej nawet więcej. Uwaga na wariant "
                 "odwrotny: gdy ramię siły jest krótsze, zyskujemy na drodze (i szybkości), "
                 "tracąc na sile — tak działa wędka i szczypce."
             ),
             expect="Siła 10× mniejsza, droga 10× większa, praca taka sama; dźwignia zmienia "
                    "rozkład siły/drogi (złota reguła mechaniki).")
]


def fill() -> None:
    register(_T)
