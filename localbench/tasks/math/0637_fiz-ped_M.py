"""fiz-ped — Fizyka: pęd i zderzenie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-ped", domain="fizyka", difficulty=3, lang="pl", title="Fizyka: pęd i zderzenie",
         prompt=("Ciało 2 kg z 3 m/s zderza się niesprężyście z ciałem 4 kg w spoczynku (zlepiają się). "
                 "Jaka jest prędkość po zderzeniu? Format: `v = <liczba> m/s`."),
         max_tokens=700,
         evaluator=has_num(1, 0.01, ["m/s", "pęd", "ped", "1"]),
         expect="v = 1 m/s (2·3 = 6 kg·m/s; m = 6 kg).")
]


def fill() -> None:
    register(_T)
