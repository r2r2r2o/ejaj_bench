"""mat-prawd-rzut — Matematyka: rzuty kostką

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.tasks._internal.ext import num

def _dice_probability(text: str) -> tuple[float, str]:
    body = text or ""
    fractions = re.findall(r"(?<![\d])([0-9]+)\s*/\s*([0-9]+)(?![\d])", body)
    fraction_ok = any(int(den) and abs(int(num) / int(den) - 1 / 6) < 1e-9
                      for num, den in fractions)
    percents = [float(x.replace(",", ".")) for x in re.findall(r"(?<![\d.,])([0-9]+(?:[.,][0-9]+)?)\s*%", body)]
    percent_ok = bool(percents) and all(abs(x - 100 / 6) <= 0.07 for x in percents)
    return (int(bool(fraction_ok)) + int(percent_ok)) / 2, f"ułamek={'ok' if fraction_ok else 'NIE'} | procent={'ok' if percent_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="mat-prawd-rzut", domain="matematyka", difficulty=2, lang="pl", title="Matematyka: rzuty kostką",
         prompt=("Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że suma oczek wyniesie 7? "
                 "Podaj ułamek i procent. Format: `P = <ułamek> = <procent>%`."),
         max_tokens=350,
         evaluator=lambda t, _="": _dice_probability(t),
         expect="P = 1/6 ≈ 16,7% (6 sprzyjających z 36).")
]


def fill() -> None:
    register(_T)
